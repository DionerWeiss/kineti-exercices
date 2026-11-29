"""Kineti mannequin renderer: desk-break rig + actions, repainted, Kineti mark on the chest, exercise props.

    blender -b <lib.blend> --python render_mannequin.py -- <out_dir> <palette> <logo.png> <job> ...
job = id:view[:prop+prop...[:upper|lower[:move]]]   (move: the action to play, default id)   view = side | front | top3q | side3q | front3q | floor | rside3q | back3q
props: chair, support, wall, roll, ball, cuff, dumbbell, bands, exercise balls (see the code)
env STILL=<fractions, e.g. 0,0.25,0.5> renders only those points of the motion.
"""
import json
import math
import os
import sys

import bpy
import numpy as np
from bpy_extras import anim_utils
from mathutils import Matrix, Quaternion, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plant_hands  # noqa: E402
import qa_pose  # noqa: E402

argv = sys.argv[sys.argv.index('--') + 1:]
OUT, PALETTE, LOGO, JOBS = argv[0], argv[1], argv[2], argv[3:]
W, H = (int(v) for v in os.environ.get('MANNEQUIN_RES', '960x540').split('x'))
STILL = bool(os.environ.get('STILL'))
QA = os.environ.get('QA')  # a folder: write the automatic pose checks of each job there (qa_pose.py, avatar only)
NORENDER = bool(os.environ.get('NORENDER'))  # with QA: only check, render nothing

PALETTES = {  # body, joints
    'azul': ('#2563EB', '#1E40AF'),
    'areia': ('#D8C3A5', '#B89F80'),
    'cinza': ('#C3C8D0', '#9AA3B0'),
    'ardosia': ('#8FA8C8', '#6B86A8'),
    'salvia': ('#A9BBA8', '#869B85'),
}


def lin(h):
    h = h.lstrip('#')
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c] + [1]


def principled(m):
    m.use_nodes = True
    nt = m.node_tree
    p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None:
        p = nt.nodes.new('ShaderNodeBsdfPrincipled')
        out = next((n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'), None) or nt.nodes.new('ShaderNodeOutputMaterial')
        nt.links.new(p.outputs[0], out.inputs['Surface'])
    return nt, p


def mat(name, color, rough=0.6):
    m = bpy.data.materials.new(name)
    _, p = principled(m)
    p.inputs['Base Color'].default_value = lin(color)
    p.inputs['Roughness'].default_value = rough
    return m


scene = bpy.context.scene
AVATAR = bool(os.environ.get('AVATAR'))  # a humanoid avatar on the same rig (avatar/fit_avatar.py): keep its materials, printed shirt and hair
arm = next(o for o in scene.objects if o.type == 'ARMATURE')
REF = scene.objects.get('mannequin_ref') if AVATAR else None  # desk-break's own mesh, hidden: grounding reference
if AVATAR:  # hair is its own mesh (SM_Char_Avatar_Hair_v8); pull every visible skinned mesh into this scene
    for o in list(bpy.data.objects):
        if o.type == 'MESH' and not o.hide_render and any(m.type == 'ARMATURE' for m in o.modifiers) and o.name not in scene.objects:
            scene.collection.objects.link(o)
body = next(o for o in scene.objects if o.type == 'MESH' and o is not REF and any(m.type == 'ARMATURE' for m in o.modifiers))
figure = [body]
if AVATAR:
    named = scene.objects.get('mannequin')
    if named is not None and named.type == 'MESH':
        body = named
    figure = [body] + [o for o in scene.objects if o.type == 'MESH' and o is not body and not o.hide_render
                       and any(m.type == 'ARMATURE' for m in o.modifiers)]
    print('AVATAR', ','.join(o.name for o in figure))
for o in list(scene.objects):
    if o not in (arm, *figure, REF):
        bpy.data.objects.remove(o)
ad = arm.animation_data or arm.animation_data_create()
ad.action = None
for b in arm.pose.bones:
    b.rotation_mode = 'QUATERNION'
    b.rotation_quaternion = (1, 0, 0, 0)
    b.location = (0, 0, 0)
bpy.context.view_layer.update()
if QA and AVATAR:
    qa_pose.init(body, arm)

body_c, joint_c = PALETTES[PALETTE]
BODY, JOINT, PROP = mat('body', body_c, 0.65), mat('joint', joint_c, 0.6), mat('prop', '#94A3B8')
if not AVATAR:
    for slot in body.material_slots:
        n = (slot.material.name if slot.material else '').lower()
        slot.material = JOINT if 'joint' in n else PROP if ('plastic' in n or 'mouse' in n) else BODY


def parent_to_bone(o, bone):
    mw = o.matrix_world.copy()
    o.parent, o.parent_type, o.parent_bone = arm, 'BONE', bone
    bpy.context.view_layer.update()
    o.matrix_world = mw


# --- Kineti mark on the chest: a subdivided plane shrink-wrapped onto the chest at rest, then baked and
# parented to the spine bone (the chest is rigid with it).
if not AVATAR:
    img = bpy.data.images.load(LOGO)
    aspect = img.size[0] / img.size[1]
    LW = 0.155
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=24, y_subdivisions=16, size=1, location=(0, -0.2, 1.325))
    logo = bpy.context.object
    logo.scale = (LW, LW / aspect, 1)
    logo.rotation_euler = (math.radians(90), 0, 0)  # face -Y (the figure's front)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    sw = logo.modifiers.new('wrap', 'SHRINKWRAP')
    sw.target, sw.wrap_method, sw.offset = body, 'PROJECT', 0.0015
    sw.use_project_y, sw.use_negative_direction, sw.use_positive_direction = True, True, True
    bpy.context.view_layer.objects.active = logo
    bpy.ops.object.modifier_apply(modifier='wrap')
    lm = bpy.data.materials.new('logo')
    nt, p = principled(lm)
    tex = nt.nodes.new('ShaderNodeTexImage')
    tex.image = img
    tex.extension = 'CLIP'
    nt.links.new(tex.outputs['Color'], p.inputs['Base Color'])
    nt.links.new(tex.outputs['Alpha'], p.inputs['Alpha'])
    p.inputs['Roughness'].default_value = 0.6
    if hasattr(lm, 'surface_render_method'):
        lm.surface_render_method = 'BLENDED'
    logo.data.materials.append(lm)
    parent_to_bone(logo, 'spine')


def to_rest():
    ad.action = None
    for b in arm.pose.bones:
        b.rotation_quaternion = (1, 0, 0, 0)
        b.location = (0, 0, 0)
    bpy.context.view_layer.update()


def to_act(act):
    ad.action = act
    if hasattr(ad, 'action_slot') and getattr(act, 'slots', None):
        ad.action_slot = act.slots[0]


def bone_head(name):
    return arm.matrix_world @ arm.pose.bones[name].head


def palm(side):
    """Palm centre from the deformed mesh: hand vertex group centroid pushed towards the fingertip."""
    deps = bpy.context.evaluated_depsgraph_get()
    ev = body.evaluated_get(deps)
    gi = body.vertex_groups['hand' + side].index
    me = ev.to_mesh()
    pts = [ev.matrix_world @ me.vertices[v.index].co for v in body.data.vertices
           if any(g.group == gi and g.weight > 0.5 for g in v.groups)]
    ev.to_mesh_clear()
    c = sum(pts, Vector()) / len(pts)
    tip = max(pts, key=lambda q: (q - c).length)
    return c + (tip - c) * 0.45


def palm_normal(side):
    """Inward-facing world-space normal out of palm `side` (towards a held object)."""
    pb = arm.pose.bones['hand' + side]
    R_h = (arm.matrix_world @ pb.matrix).to_3x3().normalized() @ pb.bone.matrix_local.to_3x3().inverted()
    return (R_h @ Vector((-1.0, 0.0, 0.0) if side == 'L' else (1.0, 0.0, 0.0))).normalized()


# --- set
bpy.ops.mesh.primitive_plane_add(size=400)
FLOOR = bpy.context.object
FLOORM = mat('floor', '#E6EAF0', 0.95)
FLOOR.data.materials.append(FLOORM)
_fnt = FLOORM.node_tree
_chk = _fnt.nodes.new('ShaderNodeTexChecker')
_chk.inputs['Color1'].default_value = lin('#E6EAF0')
_chk.inputs['Color2'].default_value = lin('#DCE2EA')
_chk.inputs['Scale'].default_value = 400 / 0.6  # 60 cm tiles on the 400 m plane
_bsdf = next(n for n in _fnt.nodes if n.type == 'BSDF_PRINCIPLED')


def floor_tiles(on):
    """Tiles show that the body travels while the camera follows it (walking)."""
    for l in list(_bsdf.inputs['Base Color'].links):
        _fnt.links.remove(l)
    if on:
        _fnt.links.new(_chk.outputs['Color'], _bsdf.inputs['Base Color'])

BED_TOP = 0.5  # with a bed, the mattress top is the mannequin's floor and the room floor sits this far below
MATTC = mat('mattress', '#F1F4F8', 0.9)
BANDC = mat('band', '#FF6D00', 0.5)
SWISSC = mat('swiss', '#5B8DEF', 0.34)
_, _sp = principled(SWISSC)
for _nm, _val in (('Coat Weight', 0.25), ('Coat Roughness', 0.12)):
    if _nm in _sp.inputs:
        _sp.inputs[_nm].default_value = _val
MATC = mat('mat', '#B9C6D6', 0.9)
CHAIRC = mat('chair', '#A0AEC0', 0.7)
STEPC = mat('step', '#8E9BAE', 0.6)
STEPTOP = mat('steptop', '#3D4A5C', 0.85)
WALLC = mat('wall', '#E8ECF1', 0.95)
ROLLC = mat('roll', '#7FB7AE', 0.8)
BALLC = mat('ball', '#F2A65A', 0.45)
_, _bp = principled(BALLC)
for _nm, _val in (('Coat Weight', 0.15), ('Coat Roughness', 0.20)):
    if _nm in _bp.inputs:
        _bp.inputs[_nm].default_value = _val
CUFFC = mat('cuff', '#3D4A5C', 0.7)
DBC = mat('db', '#46505E', 0.4)
STICKC = mat('stick', '#3F6E8C', 0.5)
TOWELC = mat('towel', '#F3EFE6', 0.95)
WOBBLEC = mat('wobble', '#7C6FD6', 0.5)
BOSUC = mat('bosu', '#2F80ED', 0.35)
MARKC = mat('mark', '#F5593D', 0.6)
TAPEC = mat('tape', '#3D4A5C', 0.8)
LADDERC = mat('ladder', '#F5B800', 0.6)
WALKERC = mat('walker', '#AEB8C6', 0.3)
WALKER_H = float(os.environ.get('WALKER_H', 0.88))  # walker grip height: the avatar's wrist crease with the arms hanging (wrist 0.90 m; palm ~0.88 m when gripping)
GRIPC = mat('grip', '#3D4A5C', 0.8)
PILLOWC = mat('pillow', '#F4F1EC', 0.95)
temp = []


def box(loc, size, m):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.scale = [s / 2 for s in size]
    o.data.materials.append(m)
    temp.append(o)
    return o


def motion_bounds(f0, f1, step=3, part='full'):
    """Box around the body (and the avatar hair) over the whole motion, and a sample of its vertices.
    part = upper (waist up) | lower (knees down) | full."""
    lo, hi, pts = Vector((1e9,) * 3), Vector((-1e9,) * 3), []
    deps = bpy.context.evaluated_depsgraph_get()
    for f in range(f0, f1 + 1, step):
        scene.frame_set(f)
        cut_up = bone_head('spine').z + 0.05
        cut_lo = max(bone_head('kneeL').z, bone_head('kneeR').z) + 0.12
        ax_ = bone_head('neck') - bone_head('hips')
        lying_ = ax_.length > 1e-6 and abs(ax_.normalized().z) < 0.6  # lying: "upper" = beyond the waist along the trunk
        ax_ = ax_.normalized() if ax_.length > 1e-6 else Vector((0, 0, 1))
        sp_ = bone_head('spine')
        for obj in figure:
            ev = obj.evaluated_get(deps)
            for k, v in enumerate(ev.to_mesh().vertices):
                p_ = ev.matrix_world @ v.co
                if part == 'upper' and (((p_ - sp_).dot(ax_) < -0.05) if lying_ else p_.z < cut_up) or part == 'lower' and p_.z > cut_lo:
                    continue
                lo = Vector(map(min, lo, p_)); hi = Vector(map(max, hi, p_))
                if k % 4 == 0:
                    pts.append(p_)
            ev.to_mesh_clear()
    scene.frame_set(f0)
    return lo, hi, pts


def chair(y_seat, y_back, back_top=1.0):
    """Seat top at 0.45, seat centred on y_seat, backrest plane at y_back (no backrest when back_top <= 0.45: a stool)."""
    box((0, y_seat, 0.43), (0.46, 0.44, 0.04), CHAIRC)
    hb = back_top - 0.45
    if hb > 0.01:
        box((0, y_back, 0.45 + hb / 2), (0.46, 0.03, hb), CHAIRC)
    sgn = 1 if y_back > y_seat else -1
    for x in (-0.2, 0.2):
        for y in (y_seat - 0.19 * sgn, y_back):
            box((x, y, 0.205), (0.03, 0.03, 0.41), CHAIRC)


def rod(r, m):
    """Unit-length cylinder along +Z from its origin, to be placed with seg_matrix."""
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1, vertices=16, location=(0, 0, 0.5))
    o = bpy.context.object
    bpy.ops.object.transform_apply(location=True)
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    o.rotation_mode = 'QUATERNION'
    temp.append(o)
    return o


def seg_matrix(a, b):
    v = b - a
    return Matrix.LocRotScale(a, Vector((0, 0, 1)).rotation_difference(v), Vector((1, 1, max(v.length, 1e-4))))


def animate(objs_fns, f0, f1):
    """Keyframes each object on every frame from a function of the current pose returning its world matrix."""
    for f in range(f0, f1 + 1):
        scene.frame_set(f)
        for o, fn in objs_fns:
            o.matrix_world = fn()
            for path in ('location', 'rotation_quaternion', 'scale'):
                o.keyframe_insert(path, frame=f)
    scene.frame_set(f0)


def foot_tip(s):
    return arm.matrix_world @ arm.pose.bones['foot' + s].tail


def bed(c, lx, ly, drop=None, frame=False):
    """Mattress whose top is the mannequin's floor (z = 0), on a frame, the room floor drop (BED_TOP) below.
    frame=True lets the camera fit the bed too (a body that leaves it, e.g. sitting up on its edge)."""
    drop = drop or BED_TOP
    base_top = drop - 0.06
    parts = [box((c.x, c.y, -0.09), (lx, ly, 0.18), MATTC),
             box((c.x, c.y, -(0.18 + base_top) / 2), (lx + 0.06, ly + 0.06, base_top - 0.18), CHAIRC)]
    for dx in (-1, 1):
        for dy in (-1, 1):
            parts.append(box((c.x + dx * (lx / 2 - 0.05), c.y + dy * (ly / 2 - 0.05), -(base_top + drop) / 2),
                             (0.06, 0.06, drop - base_top), CHAIRC))
    for o in parts:
        if not frame:
            o['noframe'] = True


def chair_side(x_back, y, out, back_top):
    """Chair beside the body: backrest plane at x_back (the hand rests on it), seat further out (out = +1 or -1)."""
    xs = x_back + 0.22 * out
    box((xs, y, 0.43), (0.44, 0.46, 0.04), CHAIRC)
    hb = back_top - 0.45
    box((x_back, y, 0.45 + hb / 2), (0.03, 0.46, hb), CHAIRC)
    for yy in (y - 0.2, y + 0.2):
        for xx in (xs + 0.19 * out, x_back):
            box((xx, yy, 0.205), (0.03, 0.03, 0.41), CHAIRC)


def cyl(loc, r, depth, axis, m, parent=None):
    rot = {'x': (0, math.radians(90), 0), 'y': (math.radians(90), 0, 0), 'z': (0, 0, 0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=32)
    o = bpy.context.object
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    temp.append(o)
    return o


def walker_parts(w, hz):
    """A rolling walker around its handle centre (origin): grips at x = +-w/2 at height 0, legs down to -hz."""
    objs = []
    for sx in (-1, 1):
        x = sx * w / 2
        g = rod(0.018, GRIPC); g.matrix_world = seg_matrix(Vector((x, 0.07, 0)), Vector((x, -0.07, 0))); objs.append(g)
        top = rod(0.012, WALKERC); top.matrix_world = seg_matrix(Vector((x, 0.14, -0.02)), Vector((x, -0.3, -0.02))); objs.append(top)
        for y in (-0.3, 0.14):
            lg = rod(0.012, WALKERC); lg.matrix_world = seg_matrix(Vector((x, y, -0.02)), Vector((x, y, -hz + 0.05))); objs.append(lg)
        objs.append(cyl((x, -0.3, -hz + 0.04), 0.04, 0.025, 'x', GRIPC))
        tip = rod(0.016, GRIPC); tip.matrix_world = seg_matrix(Vector((x, 0.14, -hz + 0.05)), Vector((x, 0.14, -hz))); objs.append(tip)
    for z in (-0.02, -0.45 * hz):
        cb = rod(0.012, WALKERC); cb.matrix_world = seg_matrix(Vector((-w / 2, -0.3, z)), Vector((w / 2, -0.3, z))); objs.append(cb)
    bpy.ops.object.empty_add(location=(0, 0, 0))
    root = bpy.context.object
    temp.append(root)
    for o in objs:
        mw = o.matrix_world.copy()
        o.parent = root
        o.matrix_world = mw
    return root


def body_np():
    """World positions of the deformed body's vertices, as an (N, 3) array."""
    deps = bpy.context.evaluated_depsgraph_get()
    ev = body.evaluated_get(deps)
    me = ev.to_mesh()
    co = np.empty(len(me.vertices) * 3, dtype=np.float64)
    me.vertices.foreach_get('co', co)
    ev.to_mesh_clear()
    M = np.array(ev.matrix_world)
    return co.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]


GRIP_T = {}  # 'on': band ends in the hands run through the fist hole (see FIST_HOLE)
# Inside the closed fist (grip shape key at 1), in the hand bone's space, placed by eye on the avatar (KinetiManReal
# b5, close-ups from three sides): the curled fingers close on a rod there that runs along the bone's local z.
FIST_HOLE = {'L': Vector((-0.0286, -0.1045, 0.0137)), 'R': Vector((0.0286, -0.1045, 0.0137))}


def hand_grip_point(side):
    """World position of the fist's hole of hand `side`."""
    return arm.matrix_world @ arm.pose.bones['hand' + side].matrix @ FIST_HOLE[side]


def band_end(e):
    s = e[1]
    if e[0] == 'h':
        return hand_grip_point(s) if GRIP_T.get('on') else palm(s)
    if e[0] in ('f', 'u', 'd'):  # round the ball of the foot (u: sole surface, d: dorsal top of forefoot)
        a, t = bone_head('foot' + s), foot_tip(s)
        pt = a + (t - a) * 0.75
        if e[0] in ('u', 'd'):
            pb = arm.pose.bones['foot' + s]
            R = (arm.matrix_world @ pb.matrix).to_3x3().normalized() @ pb.bone.matrix_local.to_3x3().inverted()
            pt = pt + R @ Vector((0, 0, -0.048 if e[0] == 'u' else 0.035))
        return pt
    if e[0] == 'a':
        return bone_head('foot' + s)
    if e[0] == 's':  # round the back, behind the shoulder (standing)
        return bone_head('arm' + s) + Vector((0, 0.1, 0))
    return bone_head('knee' + s)


def stick_end(e):
    """band_end, plus eL/eR: just behind the elbow (a dowel hooked in the elbows, behind the back)."""
    if e[0] == 'e':
        return bone_head('elbow' + e[1]) + Vector((0, 0.06, 0))
    return band_end(e)


STICK_L = 1.05  # a 105 cm dowel


def stick_seg(kind, ends):
    """(start, end) of a stick for the current pose. stick / stick-a-b: through both ends, centred;
    stickend-a-b: its end just past a. (stickfloor is placed in the job loop: its tip stays planted.)"""
    a, b = (stick_end(e) for e in ends)
    dv = (b - a).normalized()
    if kind == 'stickend':
        s0 = a - dv * 0.05
        return s0, s0 + dv * max(STICK_L, (b - a).length + 0.15)
    c, h = (a + b) / 2, max(STICK_L, (b - a).length + 0.2) / 2
    return c - dv * h, c + dv * h


SWISS_R = 0.275  # a 55 cm exercise ball
SUPPORT_BALLS = ('ballfeet', 'ballarms', 'ballhands', 'ballback')


def support_ball(kind, f0, f1, name):
    """An exercise ball on the floor under the feet / forearms / hands / upper back. On every frame it sits under
    that part, rolled outward along the line from the pelvis just far enough not to cut into the body (so it is
    tangent to a sloping leg). The part must be about a ball's height (0.55) above the floor in the move: a ground
    box at that height under it lets the build plant hands/feet on the ball (the box itself is not drawn).
    With ballhands the ball stays where it is on the first frame.
    A trailing L or R picks one side (e.g. ballfeetR: only the right heel is on it)."""
    part, side = (kind[:-1], kind[-1]) if kind[-1] in 'LR' else (kind, None)

    def anchor():
        if part == 'ballback':
            n_, s_ = bone_head('neck'), bone_head('spine')
            return n_ + (s_ - n_) * 0.48
        if part == 'ballfeet':
            ends = {s_: bone_head('foot' + s_) for s_ in 'LR'}
        elif part == 'ballarms':
            ends = {s_: (bone_head('elbow' + s_) + bone_head('hand' + s_)) / 2 for s_ in 'LR'}
        else:
            ends = {s_: (bone_head('hand' + s_) + arm.matrix_world @ arm.pose.bones['hand' + s_].tail) / 2 for s_ in 'LR'}
        return ends[side] if side else (ends['L'] + ends['R']) / 2

    bpy.ops.mesh.primitive_uv_sphere_add(radius=SWISS_R, segments=48, ring_count=24)
    sb = bpy.context.object
    sb.data.materials.append(SWISSC)
    bpy.ops.object.shade_smooth()
    temp.append(sb)
    T = np.linspace(-0.35, 0.20, 56) if part == 'ballback' else np.linspace(-0.5, 0.5, 101)
    worst_float, worst_pen, pts = 0.0, 0.0, []
    locs, scales = [], []
    for f in range(f0, f1 + 1):
        scene.frame_set(f)
        if part == 'ballhands' and side is None and f > f0:  # two-hand rest: the ball stays put (one may lift off)
            locs.append(locs[-1].copy())
            scales.append(scales[-1])
            continue
        A, hp = anchor(), bone_head('hips')
        d = np.array([A.x - hp.x, A.y - hp.y])
        d = d / (np.linalg.norm(d) or 1)
        C = np.zeros((len(T), 3))
        C[:, :2] = np.array([A.x, A.y]) + T[:, None] * d
        C[:, 2] = SWISS_R
        V = body_np()
        cl = np.array([np.sqrt(((V - c) ** 2).sum(1)).min() for c in C]) - SWISS_R
        # the nearest spot, going outward from the part (or centered for ballback), where the ball avoids cutting in
        if part == 'ballback':
            free = np.flatnonzero(cl >= -0.008)
            k = int(min(free, key=lambda idx: abs(T[idx]))) if len(free) else int(cl.argmax())
        else:
            cl_min = 0.005 if (part == 'ballhands' and side is not None) else -0.006
            free = np.flatnonzero((T >= -0.05) & (cl >= cl_min))
            k = int(free[0]) if len(free) else int(cl.argmax())
        sz, eff_cl = 1.0, float(cl[k])
        if eff_cl < -0.008:
            for cand in (0.94, 0.88, 0.82):
                xy_c = 1.0 + (1.0 - cand) * 0.25
                c_sq = np.array([C[k, 0], C[k, 1], SWISS_R * cand])
                d_norm = np.sqrt((((V - c_sq) / np.array([xy_c, xy_c, cand])) ** 2).sum(1)).min() - SWISS_R
                sz, eff_cl = cand, float(d_norm)
                if d_norm >= -0.008:
                    break
        xy_s = 1.0 + (1.0 - sz) * 0.25
        loc_f = Vector((C[k, 0], C[k, 1], SWISS_R * sz))
        sc_f = (xy_s, xy_s, sz)
        if part == 'ballback':
            up = max(0.0, min(1.0, (bone_head('neck').z - bone_head('hips').z - 0.15) / 0.25))
            if up > 0.0:
                seat_loc = Vector((hp.x, hp.y + 0.03, SWISS_R * 0.84))
                seat_sc = (1.04, 1.04, 0.84)
                loc_f = loc_f.lerp(seat_loc, up)
                sc_f = tuple(sc_f[idx] * (1.0 - up) + seat_sc[idx] * up for idx in range(3))
        worst_float, worst_pen = max(worst_float, eff_cl), min(worst_pen, eff_cl)
        if os.environ.get('BALL_DEBUG') and eff_cl > 0.02:
            print('BALLF', name, f, round(float(eff_cl), 3), 't', round(float(T[k]), 2))
        locs.append(loc_f)
        scales.append(sc_f)
    if len(locs) >= 7 and not (part == 'ballhands' and side is None):
        wt = (0.15, 0.20, 0.30, 0.20, 0.15)
        closed = (locs[-1] - locs[0]).length < 0.05
        n_l = len(locs)
        sm_locs, sm_scs = [], []
        for idx in range(n_l):
            acc_l = Vector((0.0, 0.0, 0.0))
            acc_s = [0.0, 0.0, 0.0]
            for o, w_ in zip((-2, -1, 0, 1, 2), wt):
                j = (idx + o) % (n_l - 1) if closed else min(max(idx + o, 0), n_l - 1)
                acc_l += locs[j] * w_
                for c_i in range(3):
                    acc_s[c_i] += scales[j][c_i] * w_
            sm_locs.append(acc_l)
            sm_scs.append(tuple(acc_s))
        locs, scales = sm_locs, sm_scs
    for idx, f in enumerate(range(f0, f1 + 1)):
        sb.location = locs[idx]
        sb.scale = scales[idx]
        sb.keyframe_insert('location', frame=f)
        sb.keyframe_insert('scale', frame=f)
        if (f - f0) % 3 == 0:
            pts += [locs[idx] + Vector((v[0] * scales[idx][0], v[1] * scales[idx][1], v[2] * scales[idx][2])) * SWISS_R
                    for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1))]
    scene.frame_set(f0)
    print('BALL', name, kind, 'float', round(float(worst_float), 3), 'pen', round(float(worst_pen), 3))
    return pts


world = scene.world or bpy.data.worlds.new('w')
scene.world = world
world.use_nodes = True
bg = next((n for n in world.node_tree.nodes if n.type == 'BACKGROUND'), None)
if bg is None:
    bg = world.node_tree.nodes.new('ShaderNodeBackground')
    wo = next((n for n in world.node_tree.nodes if n.type == 'OUTPUT_WORLD'), None) or world.node_tree.nodes.new('ShaderNodeOutputWorld')
    world.node_tree.links.new(bg.outputs[0], wo.inputs['Surface'])
bg.inputs['Color'].default_value = lin('#EEF1F5')
bg.inputs['Strength'].default_value = 0.82

bpy.ops.object.light_add(type='SUN')
sun = bpy.context.object
sun.data.energy, sun.data.angle = 1.55, math.radians(32)
sun.data.color = (1.0, 0.985, 0.96)
sun.rotation_euler = (math.radians(38), math.radians(15), math.radians(-30))

bpy.ops.object.light_add(type='AREA', location=(-2.6, -2.8, 1.9))
fill_light = bpy.context.object
fill_light.data.energy = 45.0
fill_light.data.size = 3.0
fill_light.data.color = (0.92, 0.96, 1.0)
if hasattr(fill_light.data, 'use_shadow'):
    fill_light.data.use_shadow = False
fill_light.rotation_euler = (math.radians(72), 0.0, math.radians(-42))

bpy.ops.object.light_add(type='AREA', location=(1.8, 2.6, 2.3))
rim_light = bpy.context.object
rim_light.data.energy = 35.0
rim_light.data.size = 2.4
rim_light.data.color = (1.0, 1.0, 1.0)
if hasattr(rim_light.data, 'use_shadow'):
    rim_light.data.use_shadow = False
rim_light.rotation_euler = (math.radians(122), 0.0, math.radians(32))
bpy.ops.object.camera_add()
cam = bpy.context.object
scene.camera = cam
cam.data.lens = 50
for engine in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try:
        scene.render.engine = engine
        break
    except TypeError:
        pass
scene.render.resolution_x, scene.render.resolution_y = W, H
scene.render.fps = 30
scene.render.image_settings.file_format = 'PNG'
scene.view_settings.view_transform = 'Standard'
_samples = os.environ.get('EEVEE_SAMPLES')  # opt-in: fewer Eevee samples render faster; 16 measured identical to the
if not _samples and os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eevee_samples.txt')):  # default (mean 0.1/255)
    _samples = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eevee_samples.txt')).read().strip()
if _samples:
    scene.eevee.taa_render_samples = int(_samples)
LOOK = os.environ.get('MANNEQUIN_LOOK', '')  # v11: 'real' = AgX tone mapping + contact AO/GI + softer shadows
if LOOK in ('real', 'ao'):
  if LOOK == 'real':
    scene.view_settings.view_transform = 'AgX'
    for lk in ('AgX - Medium High Contrast', 'Medium High Contrast'):
        try:
            scene.view_settings.look = lk
            break
        except TypeError:
            pass
    scene.view_settings.exposure = float(os.environ.get('LOOK_EXPOSURE', '0.55'))
    bg.inputs['Strength'].default_value = float(os.environ.get('LOOK_BG', '1.0'))
  ee = scene.eevee
  for k, v in (('use_raytracing', True), ('use_fast_gi', True), ('fast_gi_distance', 0.6), ('fast_gi_quality', 0.5),
               ('shadow_ray_count', 2), ('shadow_step_count', 8)):
      if hasattr(ee, k):
          setattr(ee, k, v)
  try:
      ee.ray_tracing_method = 'SCREEN'
  except (TypeError, AttributeError):
      pass
  sun.data.angle = math.radians(float(os.environ.get('LOOK_SUN_ANGLE', '18')))

DIRS = {'side': (1, 0, 0.18), 'front': (0, -1, 0.2), 'top3q': (0.55, -0.8, 0.9), 'side3q': (0.85, -0.45, 0.3), 'back': (0.35, 1, 0.25),
        'front3q': (0.5, -0.85, 0.3), 'floor': (1, -0.3, 0.6), 'rside3q': (-0.85, -0.45, 0.3), 'back3q': (0.8, 0.55, 0.35)}

RUN = ('jog', 'run', 'sprint', 'march', 'high-knee', 'butt-kick', 'skater', 'punch', 'boxing', 'jab', 'uppercut')  # avatar: loose fists (punches: a fist)
HELD = {'dumbbell', 'bandhands', 'bandanchor', 'bandanchor1', 'bandfeet', 'stick', 'walker', 'walkergo', 'pulley'}


def grips(props, s):
    """Whether hand s (L/R) holds something: a handle prop, a cane/dumbbell on that side, or a band/towel/stick end at h<s>."""
    if props & HELD or 'dumbbell' + s in props or 'cane' + s in props:
        return True
    return any(p_.startswith(('band-', 'towel-', 'stick-', 'stickend-', 'stickfloor-')) and 'h' + s in p_.split('-')[1:]
               for p_ in props)


def facing_yaw():
    """The chest's turn about z from facing -y (radians), or None when the trunk is not upright."""
    pb = arm.pose.bones['spine']
    R = (arm.matrix_world @ pb.matrix).to_3x3() @ arm.data.bones['spine'].matrix_local.to_3x3().inverted()
    if (R @ Vector((0, 0, 1))).z < 0.7:
        return None
    c = R @ Vector((0, -1, 0))
    return math.atan2(c.x, -c.y)  # Rz(yaw) takes (0, -1) to (sin yaw, -cos yaw)


def support_hands(act, props):
    """The hands holding a chair back (support: both) or the backrest of a chair beside (side: the outer one), which
    plant() keeps on it."""
    if not props & {'support', 'side'}:
        return []
    to_act(act)
    scene.frame_set(int(round(act.frame_range[0])))
    if 'support' in props:
        return ['L', 'R']
    hx = bone_head('hips').x
    return [max('LR', key=lambda s_: abs(palm(s_).x - hx))]


def prop_hands(act, props):
    """The hands that rest on a prop drawn under them (the same choice as the props code below): both on the
    chair back (support), the outer one on the chair beside (side), the still one(s) on the table, the one rolling
    the table ball."""
    if not props & {'support', 'side', 'table'} and not any(p_.startswith('tableball') for p_ in props):
        return []
    to_act(act)
    f0_, f1_ = (int(round(v)) for v in act.frame_range)
    scene.frame_set(f0_)
    out = set()
    if 'support' in props:
        out |= {'L', 'R'}
    if 'side' in props:
        hx = bone_head('hips').x
        out.add(max('LR', key=lambda s_: abs(palm(s_).x - hx)))
    tb = next((p_ for p_ in props if p_.startswith('tableball')), None)
    if tb:
        hp0 = bone_head('hips')
        out.add(tb[-1] if tb[-1] in 'LR' else max('LR', key=lambda s_: (palm(s_) - hp0).xy.length))
    if 'table' in props:
        tr = {}
        for sd in 'LR':
            ps = []
            for f in range(f0_, f1_ + 1, 3):
                scene.frame_set(f)
                ps.append(palm(sd))
            tr[sd] = max((q - ps[0]).length for q in ps)
        still = [sd for sd in tr if tr[sd] < 0.05] or [min(tr, key=tr.get)]
        out |= set([sd for sd in 'LR' if 'table' + sd in props] or still)
    scene.frame_set(f0_)
    return sorted(out)


def organic_motion(act, support, props):
    """Subtle circular smoothing + breathing + neck follow-through on non-planted upper body for natural human feel."""
    if not getattr(act, 'slots', None):
        return act
    f0_, f1_ = (int(round(v)) for v in act.frame_range)
    N = f1_ - f0_ + 1
    if N < 12:
        return act
    act = act.copy()
    bag = anim_utils.action_get_channelbag_for_slot(act, act.slots[0])
    if bag is None:
        return act
    upper_bones = ['spine', 'neck']
    for sd in 'LR':
        if sd not in support:
            upper_bones += ['arm' + sd, 'elbow' + sd, 'hand' + sd]

    def read_q(bname):
        dp = f'pose.bones["{bname}"].rotation_quaternion'
        fcs = [bag.fcurves.find(dp, index=k) for k in range(4)]
        if any(fc is None or len(fc.keyframe_points) < N for fc in fcs):
            return None
        qs = [Quaternion([fc.keyframe_points[i].co[1] for fc in fcs]).normalized() for i in range(N)]
        for i in range(1, N):
            if qs[i].dot(qs[i - 1]) < 0:
                qs[i] = -qs[i]
        return fcs, qs

    def smooth_q(qs, passes=1):
        closed = qs[0].dot(qs[-1]) > 0.999
        wt = (0.12, 0.22, 0.32, 0.22, 0.12)
        cur = list(qs)
        for _ in range(passes):
            nxt = []
            for i in range(N):
                acc = Vector((0.0, 0.0, 0.0, 0.0))
                ref_q = cur[i]
                for o, w_ in zip((-2, -1, 0, 1, 2), wt):
                    j = (i + o) % (N - 1) if closed else min(max(i + o, 0), N - 1)
                    qj = cur[j]
                    if qj.dot(ref_q) < 0:
                        qj = -qj
                    acc += Vector((qj.w, qj.x, qj.y, qj.z)) * w_
                qn = Quaternion(acc).normalized()
                if nxt and qn.dot(nxt[-1]) < 0:
                    qn = -qn
                nxt.append(qn)
            if closed:
                nxt[-1] = nxt[0].copy()
            cur = nxt
        return cur

    def write_q(fcs, qs):
        for i in range(N):
            q = qs[i]
            for k, val in enumerate((q.w, q.x, q.y, q.z)):
                fcs[k].keyframe_points[i].co[1] = val

    sp_data = None
    nk_data = None
    for bname in upper_bones:
        res = read_q(bname)
        if not res:
            continue
        fcs, qs = res
        qs = smooth_q(qs, passes=2 if bname in ('spine', 'neck') else 1)
        if bname == 'spine':
            for i in range(N):
                ang = math.radians(0.55) * math.sin(2.0 * math.pi * (i / max(N - 1, 1)))
                qs[i] = (qs[i] @ Quaternion((1.0, 0.0, 0.0), ang)).normalized()
                if i > 0 and qs[i].dot(qs[i - 1]) < 0:
                    qs[i] = -qs[i]
            sp_data = (fcs, qs)
        elif bname == 'neck':
            nk_data = (fcs, qs)
        write_q(fcs, qs)

    if sp_data and nk_data:
        _, sp_qs = sp_data
        nk_fcs, nk_qs = nk_data
        closed = nk_qs[0].dot(nk_qs[-1]) > 0.999 and sp_qs[0].dot(sp_qs[-1]) > 0.999
        mean_v = Vector((0.0, 0.0, 0.0, 0.0))
        for q in sp_qs:
            q_ = -q if q.dot(sp_qs[0]) < 0 else q
            mean_v += Vector((q_.w, q_.x, q_.y, q_.z))
        q_mean = Quaternion(mean_v).normalized()
        q_mean_inv = q_mean.inverted()
        new_nk = []
        for i in range(N):
            j = (i - 2) % (N - 1) if closed else max(0, i - 2)
            dq = (sp_qs[j] @ q_mean_inv).normalized()
            if dq.w < 0:
                dq = -dq
            follow = Quaternion().slerp(dq, 0.12)
            qn = (follow @ nk_qs[i]).normalized()
            if new_nk and qn.dot(new_nk[-1]) < 0:
                qn = -qn
            new_nk.append(qn)
        if closed:
            new_nk[-1] = new_nk[0].copy()
        write_q(nk_fcs, new_nk)
    return act


for job in JOBS:
    GRIP_T.clear()
    parts = job.split(':')
    name, view = parts[0], parts[1]
    props = set(parts[2].split('+')) if len(parts) > 2 and parts[2] else set()
    part = parts[3] if len(parts) > 3 and parts[3] else 'full'
    for o in temp:
        bpy.data.objects.remove(o)
    temp.clear()
    extra = []
    act = bpy.data.actions[parts[4] if len(parts) > 4 and parts[4] else name]  # a job may reuse another move
    support = {}
    if AVATAR:  # flat palms where a hand bears on the floor (plant_hands.py); measured with open hands
        if body.data.shape_keys:
            if body.data.shape_keys.animation_data:
                body.data.shape_keys.animation_data.action = None
            for k_ in body.data.shape_keys.key_blocks[1:]:
                if k_.name.startswith('grip_'):
                    k_.value = 0.0
        set_a = lambda a: to_act(a) if a else setattr(ad, 'action', None)  # noqa: E731
        gr0 = json.loads(act['ground']) if 'ground' in act else None
        act, target = plant_hands.reground(scene, arm, body, act, gr0, set_a, ref=REF)
        act2 = plant_hands.clear_limbs(scene, arm, body, act, gr0, set_a)
        if act2 is not act:  # limbs out of the floor: rest the body on it again
            act, _ = plant_hands.reground(scene, arm, body, act2, gr0, set_a, ref=REF, target=target)
        if not os.environ.get('NOPLANT'):  # (NOPLANT: calibration of the checks against the unplanted hands)
            act, support = plant_hands.plant(scene, arm, body, act, [s_ for s_ in 'LR' if not grips(props, s_)], set_a,
                                             ground=gr0, flat=prop_hands(act, props), pin_sides=support_hands(act, props))
            if not os.environ.get('NOUNCLIP'):
                act = plant_hands.unclip_arms(scene, arm, body, act, set_a, support)
        act = organic_motion(act, support, props)
    to_act(act)
    f0, f1 = (int(round(v)) for v in act.frame_range)
    scene.frame_start, scene.frame_end = f0, f1
    if AVATAR and body.data.shape_keys:  # the avatar's hands (fit_avatar.py grip keys): closed on what they hold,
        # a loose fist when running, curved around balls, open and flat on a floor support, relaxed otherwise
        if body.data.shape_keys.animation_data:
            body.data.shape_keys.animation_data.action = None
        relax = 0.75 if any(k in name for k in RUN) else 0.28
        has_throw_h = any(p_.startswith('throw-h') for p_ in props)
        for s_ in 'LR':
            k_ = body.data.shape_keys.key_blocks.get('grip_' + s_)
            if not k_:
                continue
            if grips(props, s_):
                k_.value = 1.0
            elif 'waistball' in props:
                wb_d = []
                for f_ in range(f0, f1 + 1):
                    scene.frame_set(f_)
                    wb_d.append((palm('L') - palm('R')).length)
                n_wb = max(f1 - f0, 1)
                idx_back = min(range(int(0.30 * n_wb), int(0.70 * n_wb) + 1), key=lambda k_: wb_d[k_])
                front_cands = [k_ for k_ in range(len(wb_d)) if k_ <= int(0.20 * n_wb) or k_ >= int(0.80 * n_wb)]
                idx_front = min(front_cands, key=lambda k_: wb_d[k_]) if front_cands else 0
                u_back = idx_back / n_wb
                u_front = idx_front / n_wb
                for f_ in range(f0, f1 + 1):
                    u_ = (f_ - f0) / n_wb
                    df_u = ((u_ - u_front + 0.5) % 1.0) - 0.5
                    db_u = u_ - u_back
                    if abs(df_u) <= 0.05 or abs(db_u) <= 0.05:
                        val_ = 0.34
                    elif 0.0 < ((u_ - u_front) % 1.0) < ((u_back - u_front) % 1.0):
                        t_r = min(max((min(abs(df_u), abs(db_u)) - 0.05) / 0.04, 0.0), 1.0)
                        val_ = (0.34 + (0.38 - 0.34) * t_r) if s_ == 'R' else (0.34 + (0.22 - 0.34) * t_r)
                    else:
                        t_l = min(max((min(abs(df_u), abs(db_u)) - 0.05) / 0.04, 0.0), 1.0)
                        val_ = (0.34 + (0.22 - 0.34) * t_l) if s_ == 'R' else (0.34 + (0.38 - 0.34) * t_l)
                    k_.value = val_
                    k_.keyframe_insert('value', frame=f_)
            elif 'heldball' in props or has_throw_h:
                k_.value = 0.48
            elif any(p_.startswith(('wallpress-h' + s_, 'ballhands' + s_, 'tableball' + s_)) for p_ in props) or 'ballhands' in props or 'tableball' in props:
                k_.value = 0.18
            elif s_ in support:
                for f_, w_ in zip(range(f0, f1 + 1), support[s_]):
                    k_.value = relax * (1 - float(w_))
                    k_.keyframe_insert('value', frame=f_)
            else:
                k_.value = relax
    scene.frame_set(f0)

    # the knee ball means seated, unless the body leans on a wall (wall squat with a ball between the knees)
    # (and only when the pelvis is at seat height: a standing squat or a bridge can hold it too)
    seated = bool(props & {'chair', 'stool', 'swissseat'} or 'ball' in props and not props & {'wallball', 'wallback'} and 0.38 < bone_head('hips').z < 0.68)
    if 'swissseat' in props:  # exercise ball as the seat: 55 cm, squashed a little under the pelvis (seat 0.45)
        hp = bone_head('hips')
        # v11: fitted to the actual body (the thicker avatar thighs sank 5 cm into the fixed ball): move it back
        # and/or squash it until no sampled frame cuts in by more than 1.2 cm
        Vs = []
        for f_ in range(f0, f1 + 1, 4):
            scene.frame_set(f_)
            v_ = body_np()
            Vs.append(v_[v_[:, 2] < 0.62])
        scene.frame_set(f0)
        Vs = np.concatenate(Vs)
        best = None
        for off in (0.03, 0.05, 0.07, 0.09, 0.11, 0.13):
            for sz in (0.87, 0.84, 0.81):
                c_ = np.array([hp.x, hp.y + off, 0.27 * sz])
                ax_ = np.array([0.27 * 1.05, 0.27 * 1.05, 0.27 * sz])
                pen = (np.sqrt((((Vs - c_) / ax_) ** 2).sum(1)).min() - 1.0) * 0.27 * sz
                if best is None or pen > best[0]:
                    best = (pen, off, sz)
                if pen >= -0.012:
                    break
            if best[0] >= -0.012:
                break
        pen, off, sz = best
        print('SWISSSEAT off', off, 'sz', sz, 'pen', round(float(pen), 3))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.27, segments=48, ring_count=24, location=(hp.x, hp.y + off, 0.27 * sz))
        o = bpy.context.object
        o.scale = (1.05, 1.05, sz)
        o.data.materials.append(SWISSC)
        bpy.ops.object.shade_smooth()
        temp.append(o)
    elif seated:
        chair(0.12, 0.33, 0.45 if 'stool' in props else 1.0)
    floor_tiles('walk' in props)
    if 'chairbehind' in props:  # a chair just behind someone standing (mini squats towards it)
        hp = bone_head('hips')
        n0 = len(temp)
        chair(0.0, 0.21, 1.0)
        for o in temp[n0:]:
            o.location.x += hp.x
            o.location.y += hp.y + 0.36
    if 'bedfit' in props:  # a bed under the pelvis of the first pose, its long side behind the legs (sitting on its edge)
        hp = bone_head('hips')
        top = hp.z - 0.075
        box((hp.x, hp.y + 0.33, top - 0.09), (1.9, 0.9, 0.18), MATTC)
        box((hp.x, hp.y + 0.33, (top - 0.18) / 2), (1.94, 0.94, top - 0.18), CHAIRC)
    if 'chairfit' in props:  # a chair under the pelvis of the first pose (sit to stand: not a seated exercise)
        hp = bone_head('hips')
        top = hp.z - 0.075
        y_back = hp.y + 0.2
        bpy.ops.object.select_all(action='DESELECT')
        n0 = len(temp)
        chair(0.0, 0.21, 1.0)
        for o in temp[n0:]:  # chair() draws around y = 0 with the seat at 0.45: move it under the pelvis
            o.location.x += hp.x
            o.location.y += hp.y - 0.04
            o.location.z += top - 0.45 if o.location.z > 0.3 else 0
            if o.location.z < 0.3:  # legs: stretch to the new seat height
                o.scale.z *= top / 0.45
                o.location.z = top / 2 - 0.02
    gr = json.loads(act['ground']) if 'ground' in act else None  # the height field the move was built on
    if gr and (any(p_.startswith(SUPPORT_BALLS) for p_ in props) or props & {'walker', 'walkergo', 'swissseat', 'table'}):
        pass  # the raised box is the top of an exercise ball (drawn by support_ball), the walker's handles or the table
    elif gr and 'chairbox' in props:  # each raised box is a chair seat, its backrest on the side away from the pelvis
        hp = bone_head('hips')
        for x0, x1, y0, y1, h in gr['boxes']:
            if h <= 0.03:
                continue
            c = Vector(((x0 + x1) / 2, (y0 + y1) / 2, 0))
            box((c.x, c.y, h - 0.02), (x1 - x0, y1 - y0, 0.04), CHAIRC)
            sy = 1 if c.y > hp.y else -1
            yb = y1 if sy > 0 else y0
            box((c.x, yb, h + 0.27), (x1 - x0, 0.03, 0.55), CHAIRC)
            for xx in (x0 + 0.03, x1 - 0.03):
                for yy in (y0 + 0.03, y1 - 0.03):
                    box((xx, yy, (h - 0.04) / 2), (0.03, 0.03, h - 0.04), CHAIRC)
    elif gr and 'pillow' in props:  # each raised box is a stack of pillows (on a small table when it is high)
        base = gr.get('base', 0)
        for x0, x1, y0, y1, h in gr['boxes']:
            if h <= base + 0.03:
                continue
            c = ((x0 + x1) / 2, (y0 + y1) / 2)
            z = base
            if h - base > 0.45:  # a table under one pillow
                box((*c, (base + h - 0.1) / 2), (x1 - x0 + 0.1, y1 - y0 + 0.1, h - 0.1 - base), CHAIRC)
                z = h - 0.1
            n = max(1, round((h - z) / 0.12))
            th = (h - z) / n
            for i_ in range(n):
                o = box((*c, z + th * (i_ + 0.5)), (x1 - x0 - 0.02 * (i_ % 2), y1 - y0, th * 0.98), PILLOWC)
                bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
                bv = o.modifiers.new('round', 'BEVEL')
                bv.width, bv.segments = min(0.04, th * 0.45), 4
                bpy.ops.object.shade_smooth()
    elif gr and props & {'wobble', 'board', 'bosu', 'bosuflat'}:  # the raised box is the top of a balance disc under the feet
        for x0, x1, y0, y1, h in gr['boxes']:
            if h <= 0.03:
                continue
            c, r = ((x0 + x1) / 2, (y0 + y1) / 2), max(x1 - x0, y1 - y0) / 2
            if 'wobble' in props:  # an air cushion
                cyl((*c, h / 2), r, h, 'z', WOBBLEC)
            elif 'board' in props:  # a round board on a half-sphere pivot
                cyl((*c, h - 0.0125), r, 0.025, 'z', STEPTOP)
                bpy.ops.mesh.primitive_uv_sphere_add(radius=h - 0.025, segments=32, ring_count=16, location=(*c, 0))
                o = bpy.context.object
                o.data.materials.append(STEPC)
                bpy.ops.object.shade_smooth()
                temp.append(o)
            elif 'bosuflat' in props:  # BOSU dome down: the flat platform on top
                cyl((*c, h - 0.015), r, 0.03, 'z', STEPTOP)
                bpy.ops.mesh.primitive_cone_add(radius1=0.1, radius2=r, depth=h - 0.03, vertices=48, location=(*c, (h - 0.03) / 2))
                o = bpy.context.object
                o.data.materials.append(BOSUC)
                bpy.ops.object.shade_smooth()
                temp.append(o)
            else:  # BOSU: a dome on a dark ring (the floor hides the lower half)
                bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=24, location=(*c, 0))
                o = bpy.context.object
                o.scale.z = (h + 0.015) / r
                o.data.materials.append(BOSUC)
                bpy.ops.object.shade_smooth()
                temp.append(o)
                cyl((*c, 0.015), r + 0.012, 0.03, 'z', STEPTOP)
    elif gr:  # each raised box drawn as an aerobic step: grey block, dark rubber top
        base = gr.get('base', 0)
        for x0, x1, y0, y1, h in gr['boxes']:
            if h <= base + 0.03:
                continue
            c = ((x0 + x1) / 2, (y0 + y1) / 2)
            if 'bed' in props:  # the raised box is a bed whose top is the box (sitting on its edge, feet on the floor)
                bed(Vector((*c, 0)), x1 - x0, y1 - y0, drop=h - base, frame=True)
                continue
            box((*c, (base + h - 0.02) / 2), (x1 - x0, y1 - y0, h - 0.02 - base), STEPC)
            box((*c, h - 0.01), (x1 - x0 + 0.006, y1 - y0 + 0.006, 0.02), STEPTOP)
    blo, bhi, bpts = motion_bounds(f0, f1)
    FLOOR.location.z = gr.get('base', 0) if gr else -BED_TOP if 'bed' in props else 0
    if 'bed' in props and not gr:
        c, ext = (blo + bhi) / 2, bhi - blo
        long_x = ext.x > ext.y
        lx = max(ext.x + 0.25, 2.0 if long_x else 0.95)
        ly = max(ext.y + 0.25, 0.95 if long_x else 2.0)
        bed(c, lx, ly)
    elif not seated and not props & {'bed', 'support', 'side', 'wall', 'walk', 'chairfit', 'wallball', 'wallback', 'table'} and bhi.z < 1.4:
        c, ext = (blo + bhi) / 2, bhi - blo
        long_x = ext.x > ext.y
        lx = max(ext.x + 0.3, 1.9 if long_x else 0.66)
        ly = max(ext.y + 0.3, 0.66 if long_x else 1.9)
        box((c.x, c.y, 0.004), (lx, ly, 0.008), MATC)['noframe'] = True
    if 'support' in props:
        pl, pr = palm('L'), palm('R')
        y = (pl.y + pr.y) / 2
        chair(y - 0.22, y, back_top=min(pl.z, pr.z) - 0.04)
    if 'side' in props:  # one hand on the backrest of a chair beside the body
        hx = bone_head('hips').x
        p_ = max((palm('L'), palm('R')), key=lambda v: abs(v.x - hx))
        out = 1 if p_.x > hx else -1
        chair_side(p_.x + 0.02 * out, p_.y, out, p_.z - 0.04)
    if 'wall' in props:  # in front of the hands, facing the way the hands reach from the pelvis (moves may be turned)
        pm = (palm('L') + palm('R')) / 2
        dv = pm - bone_head('hips')
        dv.z = 0
        dv = dv.normalized() if dv.length > 0.05 else Vector((0, -1, 0))
        # its face at the furthest the hands reach towards it over the motion (the palm point sits inside the hand)
        hv = np.flatnonzero(np.isin(np.arange(len(body.data.vertices)), [
            v.index for v in body.data.vertices for g in v.groups
            if g.weight > 0.5 and body.vertex_groups[g.group].name in ('handL', 'handR')]))
        d_ = np.array([dv.x, dv.y, 0.0])
        reach = -1e9
        for f in range(f0, f1 + 1, 2):
            scene.frame_set(f)
            reach = max(reach, float(((body_np()[hv] - np.array(pm)) @ d_).max()))
        scene.frame_set(f0)
        c = pm + dv * (reach + 0.05)
        o = box((c.x, c.y, 1.2), (1.4, 0.1, 2.4), WALLC)
        o.rotation_euler.z = math.atan2(dv.x, -dv.y)
        o['noframe'] = True
    if 'roll' in props:  # under the knees: the biggest roll on the floor that no leg vertex enters over the motion
        k = bone_head('kneeL')
        pts = []
        for f in range(f0, f1 + 1, 2):
            scene.frame_set(f)
            P = body_np()
            pts.append(P[(np.abs(P[:, 0] - k.x) < 0.3) & (P[:, 2] < k.z + 0.15)][:, 1:])
        scene.frame_set(f0)
        pts = np.vstack(pts)
        best = (0.0, k.y)
        for yc in k.y + np.linspace(-0.1, 0.1, 21):
            lo, hi = 0.02, 0.12
            for _ in range(20):
                r = (lo + hi) / 2
                ok = np.hypot(pts[:, 0] - yc, pts[:, 1] - r).min() >= r - 0.004
                lo, hi = (r, hi) if ok else (lo, r)
            if lo > best[0]:
                best = (lo, yc)
        r, yc = best
        cyl((k.x, yc, r), r, 0.42, 'x', ROLLC)
    if 'cuff' in props:
        for s, sx in (('L', 1), ('R', -1)):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.047, minor_radius=0.024, location=(0, 0, 0))
            o = bpy.context.object
            o.data.materials.append(CUFFC)
            bpy.ops.object.shade_smooth()
            o.scale = (1, 1, 1.5)
            to_rest()
            o.matrix_world = Matrix.Translation(arm.matrix_world @ (arm.pose.bones['foot' + s].head + Vector((0, 0, 0.06))))
            parent_to_bone(o, 'knee' + s)
            to_act(act)
            temp.append(o)
    db_sides = [s for s in ('L', 'R') if 'dumbbell' in props or 'dumbbell' + s in props]
    if db_sides:
        for s in db_sides:
            to_rest()
            c = palm(s) + Vector((0, 0, 0.005))
            parts_ = [cyl(c, 0.014, 0.16, 'x', DBC)]
            for dx in (-0.075, 0.075):
                parts_.append(cyl(c + Vector((dx, 0, 0)), 0.042, 0.04, 'x', DBC))
            for o in parts_:
                parent_to_bone(o, 'hand' + s)
            to_act(act)
    ball = None
    if 'ball' in props:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, segments=48, ring_count=24)
        ball = bpy.context.object
        ball['qa_held'] = True  # squeezed between the knees
        ball.data.materials.append(BALLC)
        bpy.ops.object.shade_smooth()
        ball.rotation_mode = 'QUATERNION'
        temp.append(ball)
        for f in range(f0, f1 + 1):
            scene.frame_set(f)
            kl, kr = bone_head('kneeL'), bone_head('kneeR')
            dvec = kl - kr
            gap = max(0.05, dvec.length - 0.132)
            if dvec.length > 1e-4:
                ball.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(dvec.normalized())
            ball.location = (kl + kr) / 2 + Vector((0, 0.04, 0))
            ball.scale = (max(0.32, min(1.0, gap / 0.2)), 1.0, 1.0)
            ball.keyframe_insert('location', frame=f)
            ball.keyframe_insert('rotation_quaternion', frame=f)
            ball.keyframe_insert('scale', frame=f)

    if 'table' in props:  # a table under the hand(s) that stay put; it extends away from the body
        travel = {}
        for sd in ('L', 'R'):
            ps = []
            for f in range(f0, f1 + 1, 3):
                scene.frame_set(f)
                ps.append(palm(sd))
            travel[sd] = (max((q - ps[0]).length for q in ps), ps[0])
        scene.frame_set(f0)
        still = [sd for sd in travel if travel[sd][0] < 0.05] or [min(travel, key=lambda k_: travel[k_][0])]
        still = [sd for sd in 'LR' if 'table' + sd in props] or still  # tableL/tableR: only that hand is on it
        pc = sum((travel[sd][1] for sd in still), Vector()) / len(still)
        hp = bone_head('hips')
        # oriented by the body (pelvis front / sides), not by hip -> hand: the axis closest to where the hands are
        # (a hand beside or behind the hip puts the table there, clear of the hip and thigh)
        pb_ = arm.pose.bones['hips']
        Rh_ = (arm.matrix_world @ pb_.matrix).to_3x3() @ arm.data.bones['hips'].matrix_local.to_3x3().inverted()
        fr_ = Rh_ @ Vector((0, -1, 0)); fr_.z = 0
        fr_ = fr_.normalized() if fr_.length > 1e-3 else Vector((0, -1, 0))
        rt_ = Vector((-fr_.y, fr_.x, 0))
        to_h = pc - hp; to_h.z = 0
        away = max((fr_, -fr_, rt_, -rt_), key=lambda a_: a_.dot(to_h)) if to_h.length > 0.02 else fr_
        long_ax = Vector((-away.y, away.x, 0))
        # near edge: under the elbows when the forearms rest on the table (elbow within 5 cm of the palm height),
        # else 2.5 cm past the wrist (the forearm comes up to the edge, it does not cross it)
        near, top = [], pc.z - 0.025
        for sd in still:
            el_, wr_, pm_ = bone_head('elbow' + sd), bone_head('hand' + sd), travel[sd][1]
            sh_ = bone_head('arm' + sd)
            if abs(el_.z - pm_.z) < 0.05 and sh_.z - el_.z > 0.22:  # forearm lying on it (not a straight arm reaching)
                near.append(el_.dot(away) - 0.05)
                top = min(top, el_.z - 0.045)  # (the forearm is thicker than the hand: the fingers may sit a little above)
            else:
                near.append(wr_.dot(away) + 0.025)
        s_near = min(near)
        if len(still) == 1:  # one hand on it (Codman): a small side table, clear of the other arm
            w_, dpt = 0.5, 0.5
        else:
            w_, dpt = 1.1, 0.7
        # and 3 cm clear of the body at the table-top height over the whole motion (hip, thigh, belly)
        lat_c = pc.dot(long_ax)
        for f in range(f0, f1 + 1, 3):
            scene.frame_set(f)
            V_ = body_np()
            m_ = (V_[:, 2] > top - 0.06) & (V_[:, 2] < top + 0.005)
            for sd in 'LR':  # the arms themselves rest on it: not "body" to clear
                for a_, b_, r_ in (('arm', 'elbow', 0.07), ('elbow', 'hand', 0.07)):
                    A_, B_ = np.array(bone_head(a_ + sd)[:]), np.array(bone_head(b_ + sd)[:])
                    t_ = np.clip((V_ - A_) @ (B_ - A_) / max(float((B_ - A_) @ (B_ - A_)), 1e-9), 0, 1)
                    m_ &= np.linalg.norm(V_ - (A_ + t_[:, None] * (B_ - A_)), axis=1) > r_
                m_ &= np.linalg.norm(V_ - np.array(palm(sd)[:]), axis=1) > 0.12
            if m_.any():
                lat_ = V_[m_] @ np.array(long_ax[:])
                inb = np.abs(lat_ - lat_c) < w_ / 2
                if inb.any():
                    s_body = float((V_[m_][inb] @ np.array(away[:])).max())
                    if s_body + 0.03 > s_near and s_body < pc.dot(away):  # body between the edge and the hands
                        s_near = s_body + 0.03
        scene.frame_set(f0)
        c = pc + away * (s_near + dpt / 2 - pc.dot(away))
        print('TABLE', name, [(sd, round(bone_head('elbow' + sd).z - travel[sd][1].z, 3), round(bone_head('arm' + sd).z - bone_head('elbow' + sd).z, 3)) for sd in still], 'away', tuple(round(v, 2) for v in away), 'near', round(s_near - pc.dot(away), 3), 'top', round(top, 3))
        lx, ly = abs(long_ax.x) * w_ + abs(away.x) * dpt, abs(long_ax.y) * w_ + abs(away.y) * dpt
        box((c.x, c.y, top - 0.02), (lx, ly, 0.04), CHAIRC)
        for sx in (-1, 1):
            for sy in (-1, 1):
                box((c.x + sx * (lx / 2 - 0.05), c.y + sy * (ly / 2 - 0.05), (top - 0.04) / 2), (0.04, 0.04, top - 0.04), CHAIRC)
    for te in sorted(p_ for p_ in props if p_ in ('tableelbowL', 'tableelbowR')):  # small side table under an elbow
        sd = te[-1]
        scene.frame_set(f0)
        el, pm = bone_head('elbow' + sd), palm(sd)
        hp = bone_head('hips')
        out_x = 1.0 if el.x >= hp.x else -1.0
        top = min(el.z - 0.048, pm.z - 0.042)
        w_, dpt = 0.42, 0.50
        c = Vector((el.x + out_x * (w_ / 2 - 0.06), (el.y + pm.y) / 2 - 0.04, 0.0))
        box((c.x, c.y, top - 0.02), (w_, dpt, 0.04), CHAIRC)
        for sx in (-1, 1):
            for sy in (-1, 1):
                box((c.x + sx * (w_ / 2 - 0.05), c.y + sy * (dpt / 2 - 0.05), (top - 0.04) / 2), (0.04, 0.04, top - 0.04), CHAIRC)
    if 'wallback' in props:  # wall touching the back over the whole motion (wall squat)
        box((0, bhi.y + 0.055, 1.2), (1.4, 0.1, 2.4), WALLC)['noframe'] = True
    if 'wallball' in props:  # wall behind the back, exercise ball between the lower back and the wall
        BR = 0.3
        back_ys, sp_locs = [], []
        for f in range(f0, f1 + 1):
            scene.frame_set(f)
            sp = bone_head('spine')
            V_f = body_np()
            tb_f = V_f[(np.abs(V_f[:, 2] - (sp.z + 0.08)) < 0.05) & (np.abs(V_f[:, 0] - sp.x) < 0.14)]
            by_f = float(tb_f[:, 1].max()) if len(tb_f) else sp.y + 0.10
            back_ys.append(by_f)
            sp_locs.append(sp.copy())
        if len(back_ys) >= 7:
            wt_wb = (0.15, 0.20, 0.30, 0.20, 0.15)
            n_w = len(back_ys)
            back_ys = [sum(back_ys[(idx + o) % (n_w - 1)] * w_ for o, w_ in zip((-2, -1, 0, 1, 2), wt_wb)) for idx in range(n_w)]
        wall_y = max(back_ys) + 2 * BR - 0.012
        box((0, wall_y + 0.05, 1.2), (1.4, 0.1, 2.4), WALLC)['noframe'] = True
        bpy.ops.mesh.primitive_uv_sphere_add(radius=BR, segments=48, ring_count=24)
        sb = bpy.context.object
        sb.data.materials.append(BALLC)
        bpy.ops.object.shade_smooth()
        sb.rotation_mode = 'QUATERNION'
        temp.append(sb)
        for idx, f in enumerate(range(f0, f1 + 1)):
            by_f = back_ys[idx]
            sp = sp_locs[idx]
            sy = max(0.84, min(1.0, (wall_y - by_f) / (2 * BR)))
            s_xz = 1.0 + (1.0 - sy) * 0.25
            sb.location = Vector((sp.x, (by_f + wall_y) / 2, sp.z + 0.08))
            sb.scale = (s_xz, sy, s_xz)
            sb.keyframe_insert('location', frame=f)
            sb.keyframe_insert('scale', frame=f)
        scene.frame_set(f0)

    # Elastic bands, re-placed on every frame.
    if 'bandhands' in props:  # held between the hands
        animate([(rod(0.008, BANDC), lambda: seg_matrix(palm('L'), palm('R')))], f0, f1)
    if props & {'bandanchor', 'bandanchor1'}:  # tied to a door frame: both hands, or only the hand that moves most
        scene.frame_set(f0)
        sides = ['L', 'R']
        if 'bandanchor1' in props:
            travel = {}
            for sd in sides:
                ps = []
                for f in range(f0, f1 + 1, 3):
                    scene.frame_set(f)
                    ps.append(palm(sd))
                travel[sd] = max((a - ps[0]).length for a in ps)
            sides = [max(travel, key=travel.get)]
            scene.frame_set(f0)
        p0 = sum((palm(sd) for sd in sides), Vector()) / len(sides)
        sh = sum((bone_head('arm' + sd) for sd in sides), Vector()) / len(sides)
        d = p0 - sh
        d.z = 0
        anchor = p0 + (d.normalized() if d.length > 0.05 else Vector((0, -1, 0))) * 0.55
        box((anchor.x, anchor.y, 1.0), (0.05, 0.05, 2.0), CHAIRC)['noframe'] = True
        animate([(rod(0.008, BANDC), lambda sd=sd: seg_matrix(palm(sd), anchor)) for sd in sides], f0, f1)
    if 'bandfeet' in props:  # around the feet, both ends in the hands
        mid = lambda: (foot_tip('L') + foot_tip('R')) / 2
        animate([(rod(0.008, BANDC), lambda sd=sd: seg_matrix(palm(sd), mid())) for sd in ('L', 'R')], f0, f1)
    if 'bandknees' in props:  # a loop around both thighs, just above the knees
        RT = 0.072

        def ring_c(sd):
            k, h = bone_head('knee' + sd), bone_head('leg' + sd)
            return k + (h - k).normalized() * 0.09, (k - h).normalized()

        def ring(sd):
            c, dr = ring_c(sd)
            return Matrix.LocRotScale(c, Vector((0, 0, 1)).rotation_difference(dr), Vector((1, 1, 1)))

        def strand(sgn):
            (cl, dl), (cr, dr_) = ring_c('L'), ring_c('R')
            u = (dl + dr_).normalized().cross(cr - cl).normalized() * RT * sgn
            return seg_matrix(cl + u, cr + u)

        tori = []
        for _ in range(2):
            bpy.ops.mesh.primitive_torus_add(major_radius=RT, minor_radius=0.008, major_segments=32, minor_segments=8)
            o = bpy.context.object
            o.data.materials.append(BANDC)
            o.rotation_mode = 'QUATERNION'
            temp.append(o)
            tori.append(o)
        animate([(tori[0], lambda: ring('L')), (tori[1], lambda: ring('R')),
                 (rod(0.008, BANDC), lambda: strand(1)), (rod(0.008, BANDC), lambda: strand(-1))], f0, f1)
    if 'bandankles' in props:  # a loop around both ankles
        RA = 0.055

        def aring_c(sd):
            a, k = bone_head('foot' + sd), bone_head('knee' + sd)
            return a + (k - a).normalized() * 0.07, (a - k).normalized()

        def aring(sd):
            c, dr = aring_c(sd)
            return Matrix.LocRotScale(c, Vector((0, 0, 1)).rotation_difference(dr), Vector((1, 1, 1)))

        def astrand(sgn):
            (cl, dl), (cr, dr_) = aring_c('L'), aring_c('R')
            u = (dl + dr_).normalized().cross(cr - cl).normalized() * RA * sgn
            return seg_matrix(cl + u, cr + u)

        tori = []
        for _ in range(2):
            bpy.ops.mesh.primitive_torus_add(major_radius=RA, minor_radius=0.008, major_segments=32, minor_segments=8)
            o = bpy.context.object
            o.data.materials.append(BANDC)
            o.rotation_mode = 'QUATERNION'
            temp.append(o)
            tori.append(o)
        animate([(tori[0], lambda: aring('L')), (tori[1], lambda: aring('R')),
                 (rod(0.008, BANDC), lambda: astrand(1)), (rod(0.008, BANDC), lambda: astrand(-1))], f0, f1)
    # band-<end>-<end>: ends are hL/hR (palm), fL/fR (sole, a strap round the foot), aL/aR (ankle), kL/kR (knee), sL/sR (behind the shoulder),
    # or a post F/B/L/R (world -y/+y/+x/-x) 0.6 m from the other end's start, at its height, or lo/hi (e.g. Blo).
    for bp in sorted(p_ for p_ in props if p_.startswith(('band-', 'towel-'))):  # a towel: same ends, thick and white
        ends = bp.split('-')[1:]
        scene.frame_set(f0)
        fixed = {}
        for i_, e_ in enumerate(ends):
            if e_[0] in 'FBLR' and (len(e_) == 1 or e_[1:] in ('lo', 'hi')):
                o_ = band_end(ends[1 - i_])
                dv = {'F': (0, -1), 'B': (0, 1), 'L': (1, 0), 'R': (-1, 0)}[e_[0]]
                z_ = {'lo': 0.12, 'hi': 1.95}.get(e_[1:], o_.z)
                fixed[i_] = Vector((o_.x + dv[0] * 0.6, o_.y + dv[1] * 0.6, z_))
                hx = bone_head('hips').x
                if dv[0] == 0 and abs(o_.x - hx) > 0.05:  # in front / behind: a little wider, so it runs past the body
                    fixed[i_].x += 0.12 * (1 if o_.x > hx else -1)
                box((fixed[i_].x, fixed[i_].y, 1.0), (0.05, 0.05, 2.0), CHAIRC)['noframe'] = True
        if bp.startswith('band-'):  # an end in the hand: it runs through the closed fist, a short wrapped grip in it
            GRIP_T['on'] = True
            scene.frame_set(f0)
            for e_ in ends:
                if e_[0] == 'h' and len(e_) == 2:
                    Mh = arm.matrix_world @ arm.pose.bones['hand' + e_[1]].matrix
                    g_ = cyl(Mh @ FIST_HOLE[e_[1]], 0.009, 0.075, 'z', BANDC)
                    g_.rotation_mode = 'QUATERNION'
                    g_.rotation_quaternion = Mh.to_quaternion()
                    bpy.context.view_layer.update()
                    parent_to_bone(g_, 'hand' + e_[1])
        fa = (lambda: fixed[0]) if 0 in fixed else (lambda e_=ends[0]: band_end(e_))
        fb = (lambda: fixed[1]) if 1 in fixed else (lambda e_=ends[1]: band_end(e_))
        animate([(rod(0.008, BANDC) if bp.startswith('band-') else rod(0.02, TOWELC), lambda fa=fa, fb=fb: seg_matrix(fa(), fb()))], f0, f1)
    if 'line' in props:  # a tape line on the floor, across the way the body travels, halfway
        hs = []
        for f in range(f0, f1 + 1, 2):
            scene.frame_set(f)
            hs.append(bone_head('hips'))
        scene.frame_set(f0)
        ax = 0 if max(h_.x for h_ in hs) - min(h_.x for h_ in hs) > max(h_.y for h_ in hs) - min(h_.y for h_ in hs) else 1
        mid = (max(h_[ax] for h_ in hs) + min(h_[ax] for h_ in hs)) / 2
        cx, cy = sum(h_.x for h_ in hs) / len(hs), sum(h_.y for h_ in hs) / len(hs)
        loc = (mid, cy, 0.002) if ax == 0 else (cx, mid, 0.002)
        box(loc, (0.04, 0.8, 0.004) if ax == 0 else (0.8, 0.04, 0.004), TAPEC)['noframe'] = True
    if 'marks' in props:  # dots on the floor where a foot is put down away from where it started
        def sole(s):
            return (bone_head('foot' + s) + foot_tip(s)) / 2
        scene.frame_set(f0)
        h_start = bone_head('hips')
        scene.frame_set(f1)
        walk_dv = bone_head('hips') - h_start
        walk_dv.z = 0
        tiles = (-2, -1, 0, 1, 2) if 'walk' in props and walk_dv.length > 0.15 else (0,)
        placed = []
        for s in 'LR':
            scene.frame_set(f0)
            p0 = sole(s)
            spots = []
            for f in range(f0, f1 + 1):
                scene.frame_set(f)
                q = sole(s)
                if q.z < p0.z + 0.015 and ((q - p0) * Vector((1, 1, 0))).length > 0.15:
                    if spots and (spots[-1][-1] - q).length < 0.08:
                        spots[-1].append(q)
                    else:
                        spots.append([q])
            for sp_ in spots:
                c0 = sum(sp_, Vector()) / len(sp_)
                for k_ in tiles:
                    c = c0 + walk_dv * k_
                    if not any((c.xy - p_.xy).length < 0.08 for p_ in placed):
                        placed.append(c)
                        cyl((c.x, c.y, 0.003), 0.075, 0.006, 'z', MARKC)['noframe'] = True
        scene.frame_set(f0)
    for lp in [p_ for p_ in props if p_.startswith('ladder-')]:  # an agility ladder along the way the body travels, rungs every <cm>
        S = int(lp.split('-')[1]) / 100
        hs, sol = [], []
        for f in range(f0, f1 + 1, 2):
            scene.frame_set(f)
            hs.append(bone_head('hips'))
        scene.frame_set(f0)
        ax = 0 if abs(hs[-1].x - hs[0].x) > abs(hs[-1].y - hs[0].y) else 1
        low = min(('L', 'R'), key=lambda s_: bone_head('foot' + s_).z)
        c0 = (bone_head('foot' + low) + foot_tip(low)) / 2  # the first planted foot sits mid-square
        a0, a1 = min(h_[ax] for h_ in hs) - 2.5, max(h_[ax] for h_ in hs) + 2.5
        side = hs[0][1 - ax]
        k0 = math.floor((a0 - c0[ax]) / S)
        for k in range(k0, k0 + int((a1 - a0) / S) + 3):
            a = c0[ax] + (k + 0.5) * S
            box((a, side, 0.004) if ax == 0 else (side, a, 0.004), (0.035, 0.5, 0.008) if ax == 0 else (0.5, 0.035, 0.008), LADDERC)['noframe'] = True
        L_, mid_ = a1 - a0, (a0 + a1) / 2
        for sgn in (-1, 1):
            loc = (mid_, side + sgn * 0.25, 0.004) if ax == 0 else (side + sgn * 0.25, mid_, 0.004)
            box(loc, (L_, 0.03, 0.008) if ax == 0 else (0.03, L_, 0.008), LADDERC)['noframe'] = True
    if props & {'walker', 'walkergo'}:  # a rolling walker: handles at the palms (walker: where they hold still in front)
        best, prev = None, None
        for f in range(f0, f1 + 1, 2):  # the stillest frame with both hands well in front of the pelvis, apart (a grip)
            scene.frame_set(f)
            pl, pr = palm('L'), palm('R')
            P = (pl + pr) / 2
            mv = (P - prev).length if prev is not None else 0.0
            prev = P
            if bone_head('hips').y - P.y > 0.2 and (pl - pr).length > 0.35 and (best is None or mv < best[2] - 1e-4):
                best = (P, (pl - pr).length, mv)
        best = best and best[:2]
        scene.frame_set(f0)
        P0, w = best or ((palm('L') + palm('R')) / 2 + Vector((0, -0.3, 0)), 0.5)
        if 'walkergo' in props:
            P0 = (palm('L') + palm('R')) / 2
            w = (palm('L') - palm('R')).length
        P0 = Vector((P0.x, P0.y, WALKER_H))  # a real walker's height, not the palms' (the moves put the grips there)
        wr = walker_parts(max(w, 0.46), P0.z)
        if 'walkergo' in props:
            def wk():
                P = (palm('L') + palm('R')) / 2
                return Matrix.Translation(Vector((P.x, P.y, max(P.z, P0.z))))
            animate([(wr, wk)], f0, f1)
            for f in range(f0, f1 + 1, 4):
                scene.frame_set(f)
                P = (palm('L') + palm('R')) / 2
                extra += [P + Vector((0.3, 0.2, 0)), P + Vector((-0.3, -0.35, -P0.z))]
            scene.frame_set(f0)
        else:
            wr.location = P0
            extra += [P0 + Vector((0.3, 0.2, 0)), P0 + Vector((-0.3, -0.35, -P0.z))]
    for cp in [p_ for p_ in props if p_ in ('caneL', 'caneR')]:  # a walking cane from the palm to the floor
        sd = cp[-1]
        out = 1 if sd == 'L' else -1

        def cane_shaft(sd=sd, out=out):
            t = palm(sd)
            return seg_matrix(Vector((t.x + out * 0.04, t.y - 0.02, 0)), t + Vector((0, 0, 0.03)))

        def cane_grip(sd=sd):
            t = palm(sd) + Vector((0, 0, 0.03))
            return seg_matrix(t + Vector((0, 0.03, 0)), t + Vector((0, -0.11, 0)))
        animate([(rod(0.012, STICKC), cane_shaft), (rod(0.015, GRIPC), cane_grip)], f0, f1)
    # Balls that leave the hands: throw-<holder>-<target>-<t0>_<t1>[-<t0>_<t1>...]. Between t0 and t1 (fractions of the
    # clip) the ball flies from the holder to the target and back; otherwise it sits at the holder: h (between the palms),
    # fL/fR (on the floor in front of the foot). Targets: wall/wallL/wallR (a wall 0.8 m away), floor (a bounce halfway),
    # floorx (the same, alternately to the left and right), up (a toss of 0.55 m).
    BR_ = 0.11

    def over_frames(fn, step):
        vals = []
        for f_ in range(f0, f1 + 1, step):
            scene.frame_set(f_)
            vals.append(fn())
        scene.frame_set(f0)
        return vals
    for tp in [p_ for p_ in props if p_.startswith('throw-')]:
        _, holder, target, *wins = tp.split('-')
        wins = [tuple(float(v) for v in w.split('_')) for w in wins]

        def hold_at(holder=holder):
            if holder == 'h':
                return (palm('L') + palm('R')) / 2 + Vector((0, -0.03, 0))
            t = foot_tip(holder[1])
            return Vector((t.x, t.y - BR_, BR_))
        N = f1 - f0
        wall = None
        if target.startswith('wall'):
            dv = {'wall': Vector((0, -1, 0)), 'wallL': Vector((1, 0, 0)), 'wallR': Vector((-1, 0, 0))}[target]
            far = max(over_frames(lambda: hold_at().dot(dv), 3))
            scene.frame_set(f0)
            wall = (dv, far + 0.8)
            c0 = hold_at()
            c0 = c0 - dv * c0.dot(dv) + dv * (wall[1] + 0.02)
            sz = (1.4, 0.04, 3) if dv.x == 0 else (0.04, 1.4, 3)
            box((c0.x, c0.y, 1.5), sz, WALLC)['noframe'] = True
        pos_ = {}
        for f in range(f0, f1 + 1):
            scene.frame_set(f)
            pos_[f] = hold_at()
        out = {}
        for f in range(f0, f1 + 1):
            u = (f - f0) / N
            w = next(((a, b, k) for k, (a, b) in enumerate(wins) if a <= u <= b), None)
            if not w:
                out[f] = pos_[f]
                continue
            a, b, k = w
            fa, fb = f0 + round(a * N), f0 + round(b * N)
            P0, P1 = pos_[fa], pos_[fb]
            v = (u - a) / (b - a)
            if target.startswith('wall'):
                dv, d = wall
                T = (P0 + P1) / 2
                T = T - dv * T.dot(dv) + dv * (d - BR_)
                T.z = (P0.z + 0.1) if holder == 'h' else BR_
            elif target.startswith('floor'):
                T = (P0 + P1) / 2
                T = Vector((T.x + (0.2 * (1 if k % 2 == 0 else -1) if target == 'floorx' else 0), T.y - 0.05, BR_))
            else:
                T = (P0 + P1) / 2 + Vector((0, 0, 0.55))
            if target == 'up':
                q = P0.lerp(P1, v)
                q.z += 0.55 * math.sin(math.pi * v) + (P0.z + (P1.z - P0.z) * v - q.z)
                out[f] = q
            else:
                q = P0.lerp(T, v * 2) if v < 0.5 else T.lerp(P1, v * 2 - 1)
                if target.startswith('wall') and holder == 'h':
                    q.z += 0.08 * math.sin(math.pi * (v * 2 % 1))
                out[f] = q
        bpy.ops.mesh.primitive_uv_sphere_add(radius=BR_, segments=32, ring_count=16)
        tb = bpy.context.object
        tb.data.materials.append(BALLC)
        bpy.ops.object.shade_smooth()
        tb.rotation_mode = 'QUATERNION'
        tb['qa_free'] = True  # flies away from the body on purpose
        temp.append(tb)
        for f in range(f0, f1 + 1):
            tb.location = out[f]
            tb.keyframe_insert('location', frame=f)
        extra += [out[f] + Vector((0, 0, BR_)) for f in range(f0, f1 + 1, 3)] + [out[f] - Vector((0, 0, BR_)) for f in range(f0, f1 + 1, 3)]
        scene.frame_set(f0)
    if 'waistball' in props:  # passed round the waist: flush on palm with dynamic closest-hand transfers + post-smooth trunk clearance
        RBW = 0.072
        bpy.ops.mesh.primitive_uv_sphere_add(radius=RBW, segments=32, ring_count=16)
        wb = bpy.context.object
        wb.data.materials.append(BALLC)
        bpy.ops.object.shade_smooth()
        wb['qa_held'] = True
        temp.append(wb)
        wb_trunk_gids = {body.vertex_groups[g].index for g in ('hips', 'spine', 'legL', 'legR') if g in body.vertex_groups}
        wb_trunk_idx = np.array([v.index for v in body.data.vertices if any(g.group in wb_trunk_gids and g.weight > 0.3 for g in v.groups)], dtype=np.int64)
        frames_wb = list(range(f0, f1 + 1))
        n_wb = len(frames_wb)
        N_wb = max(n_wb - 1, 1)
        cR_list, cL_list, V_tr_list, hp_list = [], [], [], []
        for f in frames_wb:
            scene.frame_set(f)
            cR_list.append(palm('R') + palm_normal('R') * (RBW + 0.008))
            cL_list.append(palm('L') + palm_normal('L') * (RBW + 0.008))
            V_tr_list.append(body_np()[wb_trunk_idx].copy() if len(wb_trunk_idx) else None)
            hp_list.append(bone_head('hips').copy())
        i_back = min(range(int(0.30 * N_wb), int(0.70 * N_wb) + 1), key=lambda k_: (cL_list[k_] - cR_list[k_]).length)
        f_cands = [k_ for k_ in range(n_wb) if k_ <= int(0.15 * N_wb) or k_ >= int(0.85 * N_wb)]
        i_front = min(f_cands, key=lambda k_: (cL_list[k_] - cR_list[k_]).length) if f_cands else 0
        closed_wb = (cR_list[-1] - cR_list[0]).length < 0.05 and (cL_list[-1] - cL_list[0]).length < 0.05
        per_wb = max(n_wb - 1, 1) if closed_wb else n_wb
        half_win = max(2, int(round(0.032 * N_wb)))
        ss = lambda t: t * t * (3.0 - 2.0 * t)
        wb_locs = []
        for idx in range(n_wb):
            df = ((idx - (i_front % per_wb) + per_wb // 2) % per_wb) - per_wb // 2
            db = idx - i_back
            if abs(df) < half_win:
                wL = 1.0 - ss(min(max((df + half_win) / (2.0 * half_win), 0.0), 1.0))
            elif abs(db) < half_win:
                wL = ss(min(max((db + half_win) / (2.0 * half_win), 0.0), 1.0))
            elif 0 < ((idx - (i_front % per_wb)) % per_wb) < ((i_back - (i_front % per_wb)) % per_wb):
                wL = 0.0
            else:
                wL = 1.0
            wb_locs.append(cR_list[idx].lerp(cL_list[idx], wL))
        if n_wb >= 5:
            wb_locs = [
                (wb_locs[(idx - 1) % (n_wb - 1) if closed_wb else max(0, idx - 1)] * 0.20
                 + wb_locs[idx] * 0.60
                 + wb_locs[(idx + 1) % (n_wb - 1) if closed_wb else min(n_wb - 1, idx + 1)] * 0.20)
                for idx in range(n_wb)
            ]

        def clamp_trunk(locs, target_gap, max_push):
            out = []
            for idx, c in enumerate(locs):
                c = c.copy()
                V_tr = V_tr_list[idx]
                if V_tr is not None:
                    dmin = float(np.sqrt(((V_tr - np.array(c)) ** 2).sum(1)).min())
                    if dmin < RBW + target_gap:
                        hp = hp_list[idx]
                        rad = Vector((c.x - hp.x, c.y - hp.y, 0.0))
                        rad = rad.normalized() if rad.length > 0.02 else Vector((0.0, -1.0, 0.0))
                        c += rad * min(max_push, (RBW + target_gap) - dmin)
                out.append(c)
            return out

        wb_locs = clamp_trunk(wb_locs, 0.006, 0.09)
        if n_wb >= 5:
            wb_locs = [
                (wb_locs[(idx - 1) % (n_wb - 1) if closed_wb else max(0, idx - 1)] * 0.15
                 + wb_locs[idx] * 0.70
                 + wb_locs[(idx + 1) % (n_wb - 1) if closed_wb else min(n_wb - 1, idx + 1)] * 0.15)
                for idx in range(n_wb)
            ]
            wb_locs = clamp_trunk(wb_locs, 0.002, 0.09)
        for idx, f in enumerate(frames_wb):
            wb.location = wb_locs[idx]
            wb.keyframe_insert('location', frame=f)
        scene.frame_set(f0)
    # pball-<size>-<part>[0]: a small ball on the floor under a part (v: 22 cm ball, t: tennis ball; parts hL/hR palm,
    # fL/fR sole, cL/cR calf, kL/kR back of the knee); a trailing 0 leaves it where it was at the first frame.
    for pp in [p_ for p_ in props if p_.startswith('pball-')]:
        _, size, part = pp.split('-')
        static = part.endswith('0')
        part = part[:2]
        r = {'v': 0.11, 't': 0.034}[size]
        sd_pb = part[1]
        pb_gmap = {'h': ('hand' + sd_pb,), 'f': ('foot' + sd_pb,), 'c': ('knee' + sd_pb, 'foot' + sd_pb), 'k': ('leg' + sd_pb, 'knee' + sd_pb)}
        pb_gids = {body.vertex_groups[g].index for g in pb_gmap[part[0]] if g in body.vertex_groups}
        pb_idx = np.array([v.index for v in body.data.vertices if any(g.group in pb_gids and g.weight > 0.3 for g in v.groups)], dtype=np.int64)
        arm_gids = {body.vertex_groups[g].index for g in ('hand' + sd_pb, 'elbow' + sd_pb) if g in body.vertex_groups}
        pb_other_idx = np.array([v.index for v in body.data.vertices if not any(g.group in arm_gids and g.weight > 0.2 for g in v.groups)], dtype=np.int64) if part[0] == 'h' else np.empty(0, dtype=np.int64)

        def under(part=part, r=r, pb_idx=pb_idx, pb_other_idx=pb_other_idx):
            sd = part[1]
            if part[0] == 'h':
                q = palm(sd)
            elif part[0] == 'f':
                q = (bone_head('foot' + sd) + foot_tip(sd)) / 2
            elif part[0] == 'c':
                q = (bone_head('knee' + sd) + bone_head('foot' + sd)) / 2
            else:
                q = bone_head('knee' + sd)
            qx, qy = q.x, q.y
            if part[0] == 'h' and (q.z - FLOOR.location.z) < 2 * r:
                el = bone_head('elbow' + sd)
                fwd = Vector((q.x - el.x, q.y - el.y, 0.0))
                if fwd.length > 0.02:
                    fwd.normalize()
                    qx += fwd.x * 0.03
                    qy += fwd.y * 0.03

            def calc_sz(cx, cy):
                z_low = q.z
                if len(pb_idx):
                    P_l = body_np()[pb_idx]
                    near = P_l[((P_l[:, 0] - cx) ** 2 + (P_l[:, 1] - cy) ** 2) < (0.12 ** 2)]
                    use_p = near if len(near) else P_l
                    z_low = float(use_p[:, 2].min())
                return max(0.45, min(1.0, (z_low - FLOOR.location.z - 0.002) / (2 * r))) if (z_low - FLOOR.location.z) < 2 * r else 1.0

            sz = calc_sz(qx, qy)
            if part[0] == 'h' and len(pb_other_idx):
                V_other = body_np()[pb_other_idx]
                hp = bone_head('hips')
                out_xy = Vector((qx - hp.x, qy - hp.y, 0.0))
                out_xy = out_xy.normalized() if out_xy.length > 0.02 else Vector((1 if sd == 'L' else -1, 0, 0))
                nudged = False
                for _ in range(8):
                    cz = FLOOR.location.z + r * sz
                    dmin = float(np.sqrt(((V_other - np.array([qx, qy, cz])) ** 2).sum(1)).min())
                    if dmin >= r + 0.004:
                        break
                    qx += out_xy.x * 0.012
                    qy += out_xy.y * 0.012
                    nudged = True
                if nudged:
                    sz = calc_sz(qx, qy)
            return Matrix.LocRotScale(Vector((qx, qy, FLOOR.location.z + r * sz)), Quaternion(), Vector((1.0, 1.0, sz)))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=32, ring_count=16)
        pb = bpy.context.object
        pb.data.materials.append(BALLC if size == 'v' else mat('tennis', '#C8E64A', 0.7))
        bpy.ops.object.shade_smooth()
        pb.rotation_mode = 'QUATERNION'
        temp.append(pb)
        if static:
            scene.frame_set(f0)
            pb.matrix_world = under()
        else:
            animate([(pb, under)], f0, f1)
    # wallpress-<end>-<dir>: a ball between a hand or foot (band_end codes) and a wall beyond it (F/B/L/R), the wall
    # where the ball touches it at its furthest.
    for wp in [p_ for p_ in props if p_.startswith('wallpress-')]:
        _, end, dr = wp.split('-')
        dv = {'F': Vector((0, -1, 0)), 'B': Vector((0, 1, 0)), 'L': Vector((1, 0, 0)), 'R': Vector((-1, 0, 0))}[dr]
        rb = 0.11
        wp_gmap = {'h': ('hand' + end[1],), 'f': ('foot' + end[1],), 'u': ('foot' + end[1],), 'd': ('foot' + end[1],), 'a': ('foot' + end[1],), 'k': ('leg' + end[1], 'knee' + end[1])}
        wp_gids = {body.vertex_groups[g].index for g in wp_gmap.get(end[0], ()) if g in body.vertex_groups}
        wp_idx = np.array([v.index for v in body.data.vertices if any(g.group in wp_gids and g.weight > 0.3 for g in v.groups)], dtype=np.int64)

        def wp_center(end=end, dv=dv, wp_idx=wp_idx):
            c = band_end(end)
            if len(wp_idx):
                P_part = body_np()[wp_idx]
                if end[0] == 'k':
                    band = P_part[np.abs(P_part[:, 2] - c.z) < 0.09]
                    if len(band):
                        P_part = band
                surf_d = float((P_part @ np.array(dv)).max())
            else:
                surf_d = c.dot(dv) + 0.04
            pos = c + dv * (surf_d - c.dot(dv) + rb + (-0.012 if end[0] == 'k' else 0.000))
            pos.z = max(pos.z, FLOOR.location.z + rb)
            return pos

        far_c = max(over_frames(lambda: wp_center().dot(dv), 2))
        scene.frame_set(f0)
        c0 = wp_center()
        w0 = c0 - dv * c0.dot(dv) + dv * (far_c + rb + 0.02)
        box((w0.x, w0.y, 1.5), (1.4, 0.04, 3) if dv.x == 0 else (0.04, 1.4, 3), WALLC)['noframe'] = True
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rb, segments=32, ring_count=16)
        wb = bpy.context.object
        wb.data.materials.append(BALLC)
        bpy.ops.object.shade_smooth()
        wb.rotation_mode = 'QUATERNION'
        temp.append(wb)

        def wp_xform(fn=wp_center, dv=dv, far_c=far_c):
            pos = fn()
            gap_w = far_c - pos.dot(dv)
            if gap_w < 0.025:
                sc_d = max(0.92, 1.0 - (0.025 - gap_w) * 1.5)
                sc = Vector((sc_d, 1.0, 1.0)) if abs(dv.x) > 0.5 else Vector((1.0, sc_d, 1.0))
                pos = pos + dv * (gap_w * 0.5)
            else:
                sc = Vector((1.0, 1.0, 1.0))
            return Matrix.LocRotScale(pos, Quaternion(), sc)

        animate([(wb, wp_xform)], f0, f1)
    # wallat-<end>-<dir>[p]: a flat wall (or, with p, a 12 cm door-frame post) touching a hand, foot, knee or the
    # outside of an elbow (band_end codes plus eL/eR) where it reaches furthest towards F/B/L/R (isometric presses).
    for wa in [p_ for p_ in props if p_.startswith('wallat-')]:
        _, end, dr = wa.split('-')
        post = dr.endswith('p')
        dv = {'F': Vector((0, -1, 0)), 'B': Vector((0, 1, 0)), 'L': Vector((1, 0, 0)), 'R': Vector((-1, 0, 0))}[dr[0]]
        pt = (lambda s=end[1]: bone_head('elbow' + s)) if end[0] == 'e' else (lambda e=end: band_end(e))
        reach = over_frames(lambda: pt().copy(), 2)
        c0 = max(reach, key=lambda q: q.dot(dv))  # the post / wall sits where the part reaches furthest
        far = c0.dot(dv)
        c0 = c0 - dv * c0.dot(dv) + dv * (far + {'e': 0.045, 'k': 0.055, 'h': 0.03}.get(end[0], 0.04) + 0.02)
        w_ = 0.12 if post else 1.4
        box((c0.x, c0.y, 1.2 if post else 1.5), (w_, 0.04, 2.4 if post else 3) if dv.x == 0 else (0.04, w_, 2.4 if post else 3),
            CHAIRC if post else WALLC)['noframe'] = True
    for ap in [p_ for p_ in props if p_.startswith('armpillow')]:  # armpillowL/R: a folded pillow between elbow and trunk
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=32, ring_count=16)
        apo = bpy.context.object
        apo.data.materials.append(PILLOWC)
        bpy.ops.object.shade_smooth()
        apo.rotation_mode = 'QUATERNION'
        temp.append(apo)

        def apm(s=ap[-1]):
            e = bone_head('elbow' + s)
            sp = bone_head('spine')
            t = Vector((sp.x, e.y, e.z))
            dvec = e - t
            gap = max(dvec.length - 0.045 - 0.12, 0.04)
            c = e - dvec.normalized() * (0.045 + gap / 2)
            return Matrix.LocRotScale(c + Vector((0, 0, 0.04)), Vector((1, 0, 0)).rotation_difference(dvec), Vector((gap / 2 + 0.01, 0.12, 0.14)))
        animate([(apo, apm)], f0, f1)
    tbp = next((p_ for p_ in props if p_.startswith('tableball')), None)
    if tbp:  # tableball[L|R]: a 40 cm ball on a table under the palm that rolls it (default: the one furthest forward)
        RB = 0.2
        hp0 = bone_head('hips')
        sd = tbp[-1] if tbp[-1] in 'LR' else max('LR', key=lambda s_: (palm(s_) - hp0).xy.length)
        top = min(over_frames(lambda: palm(sd).z, 2)) - 2 * RB - 0.01
        pc = palm(sd)
        box((pc.x, pc.y, top - 0.02), (0.8, 0.6, 0.04), CHAIRC)
        for sx in (-1, 1):
            for sy in (-1, 1):
                box((pc.x + sx * 0.35, pc.y + sy * 0.25, (top - 0.04) / 2), (0.04, 0.04, top - 0.04), CHAIRC)
        bpy.ops.mesh.primitive_uv_sphere_add(radius=RB, segments=48, ring_count=24)
        tb = bpy.context.object
        tb.data.materials.append(SWISSC)
        bpy.ops.object.shade_smooth()
        tb.rotation_mode = 'QUATERNION'
        temp.append(tb)
        animate([(tb, lambda: Matrix.Translation(Vector((palm(sd).x, palm(sd).y, top + RB))))], f0, f1)
    if 'pulley' in props:  # an overhead pulley above and behind the head, a rope from hand to hand over it
        scene.frame_set(f0)
        hd = bone_head('neck')
        P = Vector((hd.x, hd.y + 0.25, hd.z + 0.75))
        cyl((P.x, P.y, P.z), 0.05, 0.02, 'x', GRIPC)
        box((P.x, P.y + 0.06, P.z + 0.3), (0.04, 0.04, 0.6), CHAIRC)['noframe'] = True
        extra.append(P + Vector((0, 0, 0.06)))
        animate([(rod(0.006, BANDC), lambda: seg_matrix(palm('L'), P)), (rod(0.006, BANDC), lambda: seg_matrix(palm('R'), P))], f0, f1)
    if 'kneepillow' in props:  # a folded pillow squeezed between the knees
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=32, ring_count=16)
        kp = bpy.context.object
        kp.data.materials.append(PILLOWC)
        bpy.ops.object.shade_smooth()
        kp.rotation_mode = 'QUATERNION'
        temp.append(kp)

        def kpm():
            a, b = bone_head('kneeL'), bone_head('kneeR')
            gap = max((a - b).length - 0.1, 0.04)
            return Matrix.LocRotScale((a + b) / 2, Vector((1, 0, 0)).rotation_difference(a - b), Vector((gap / 2 + 0.01, 0.13, 0.11)))
        animate([(kp, kpm)], f0, f1)
    if 'heldball' in props:  # a ball held between the palms
        min_gap = min(over_frames(lambda: (palm('L') - palm('R')).length, 2))
        scene.frame_set(f0)
        rb = min(max(min_gap / 2 - 0.042, 0.065), 0.24)
        print('HELDBALL', name, 'min_palms', round(min_gap, 3), 'r', round(rb, 3))
        bpy.ops.mesh.primitive_uv_sphere_add(radius=rb, segments=48, ring_count=24)
        hb = bpy.context.object
        hb.data.materials.append(BALLC)
        bpy.ops.object.shade_smooth()
        hb.rotation_mode = 'QUATERNION'
        hb['qa_held'] = True  # held, not a support
        temp.append(hb)
        animate([(hb, lambda: Matrix.Translation((palm('L') + palm('R')) / 2))], f0, f1)
        for f in range(f0, f1 + 1, 3):
            scene.frame_set(f)
            c_ = (palm('L') + palm('R')) / 2
            extra += [c_ + Vector(v) * rb for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        scene.frame_set(f0)
    for kind in sorted(p_ for p_ in props if p_.startswith(SUPPORT_BALLS)):
        extra += support_ball(kind, f0, f1, name)
        if 'ballwall' in props:  # a wall just beyond the ball, on the side away from the pelvis (first frame)
            scene.frame_set(f0)
            c = temp[-1].matrix_world.translation.copy()
            d = c - bone_head('hips')
            d = Vector((math.copysign(1, d.x), 0, 0)) if abs(d.x) > abs(d.y) else Vector((0, math.copysign(1, d.y), 0))
            w = c + d * (SWISS_R + 0.02)
            box((w.x, w.y, 1.2), (0.04, 1.4, 2.4) if d.x else (1.4, 0.04, 2.4), WALLC)['noframe'] = True
    # Sticks: stick (through both palms), stick-<a>-<b>, stickend-<a>-<b>, stickfloor-<a>[-<b>] (see stick_seg).
    for sp in sorted(p_ for p_ in props if p_ == 'stick' or p_.startswith(('stick-', 'stickend-', 'stickfloor-'))):
        kind, *ends = sp.split('-')
        ends = ends or ['hL', 'hR']
        scene.frame_set(f0)
        if kind == 'stickfloor':  # planted under the hand(s) of the first frame, length fixed from there
            top = sum((stick_end(e) for e in ends), Vector()) / len(ends)
            tip = Vector((top.x, top.y, FLOOR.location.z))
            L0 = (top - tip).length + 0.06

            def seg(ends=ends, tip=tip, L0=L0):
                top = sum((stick_end(e) for e in ends), Vector()) / len(ends)
                dv = top - tip
                return tip, tip + dv.normalized() * max(L0, dv.length + 0.04)
        else:
            def seg(kind=kind, ends=ends):
                return stick_seg(kind, ends)
        animate([(rod(0.013, STICKC), lambda seg=seg: seg_matrix(*seg()))], f0, f1)
        for f in range(f0, f1 + 1, 3):
            scene.frame_set(f)
            extra += list(seg())
        scene.frame_set(f0)

    # Frame the whole motion: the body's vertices over every sampled frame, plus the props (not the mat or wall).
    lo, hi, pts = motion_bounds(f0, f1, part=part) if part != 'full' else (blo.copy(), bhi.copy(), list(bpts))
    if 'walk' in props:  # the camera follows: frame the body around the hips, frame by frame
        pts, h0 = [], bone_head('hips')
        deps = bpy.context.evaluated_depsgraph_get()
        for f in range(f0, f1 + 1, 3):
            scene.frame_set(f)
            dv = bone_head('hips') - h0
            dv.z = 0
            for obj in figure:
                ev = obj.evaluated_get(deps)
                pts += [ev.matrix_world @ v.co - dv for k_, v in enumerate(ev.to_mesh().vertices) if k_ % 4 == 0]
                ev.to_mesh_clear()
        scene.frame_set(f0)
        lo = Vector(map(min, *pts)) if False else Vector([min(p_[i] for p_ in pts) for i in range(3)])
        hi = Vector([max(p_[i] for p_ in pts) for i in range(3)])
    if part == 'full':
        scene.frame_set(f0)
        deps = bpy.context.evaluated_depsgraph_get()
        for o in temp:
            if o.get('noframe') or o.type != 'MESH':
                continue
            ev = o.evaluated_get(deps)
            pts += [ev.matrix_world @ v.co for v in ev.to_mesh().vertices]
            ev.to_mesh_clear()
        pts += extra  # moving props, over the whole motion
    if 'bed' in props and part == 'full':
        pts += [Vector((p_.x, p_.y, -0.3)) for p_ in pts if p_.z < 0.1]  # some of the bed under the body
    if (seated or props & {'support', 'side', 'chairfit', 'table', 'tableelbowL', 'tableelbowR'}) and part != 'upper':
        pts += [Vector((p_.x, p_.y, 0)) for p_ in pts if p_.z < 0.3]  # keep the floor under the feet in view
    centre, size = (lo + hi) / 2, (hi - lo)
    d = Vector(DIRS[view])
    tr_ = []  # the trunk axis over the motion: a seated body with the arms wide has a flat, wide box but is not lying
    for f in range(f0, f1 + 1, max(1, (f1 - f0) // 8)):
        scene.frame_set(f)
        tr_.append((bone_head('neck') - bone_head('hips')).normalized())
    scene.frame_set(f0)
    trunk_lying = sum(abs(t_.z) < 0.6 for t_ in tr_) * 2 >= len(tr_)
    if size.z < 0.75 * max(size.x, size.y) and size.x > size.y and trunk_lying:
        # lying along X: "side" should look across the body, so turn the views 90 degrees
        d = Matrix.Rotation(math.radians(-90), 3, 'Z') @ d
    else:  # upright but turned (desk-break moves come rotated, e.g. hips [0,-70,0]): the views follow the chest
        scene.frame_set(f0)
        yaw = facing_yaw()
        if yaw is not None and abs(yaw) > math.radians(25):
            d = Matrix.Rotation(yaw, 3, 'Z') @ d
            print('FACING', name, round(math.degrees(yaw)))
    d = d.normalized()
    th = math.tan(cam.data.angle_x / 2)  # sensor fit AUTO, landscape: angle_x is the width
    tv = th * H / W
    fill = 0.84 if part == 'full' else 0.8
    right = d.cross(Vector((0, 0, 1))).normalized()
    up = right.cross(d).normalized()
    for _ in range(4):  # fit width and height separately, then re-centre on the projected extent
        rel = [p_ - centre for p_ in pts]
        dist = max([(0.5 if part == 'full' else 0.32) / tv] +
                   [r.dot(d) + max(abs(r.dot(right)) / (th * fill), abs(r.dot(up)) / (tv * fill)) for r in rel])
        xs = [r.dot(right) / (dist - r.dot(d)) for r in rel]
        ys = [r.dot(up) / (dist - r.dot(d)) for r in rel]
        centre = centre + right * (max(xs) + min(xs)) / 2 * dist + up * (max(ys) + min(ys)) / 2 * dist
    cam.location = centre + d * dist
    cam.rotation_euler = (centre - cam.location).to_track_quat('-Z', 'Y').to_euler()
    if cam.animation_data:
        cam.animation_data_clear()
    if 'walk' in props:
        base = cam.location.copy()
        h0 = bone_head('hips')
        for f in range(f0, f1 + 1):
            scene.frame_set(f)
            dv = bone_head('hips') - h0
            cam.location = base + Vector((dv.x, dv.y, 0))
            cam.keyframe_insert('location', frame=f)
        scene.frame_set(f0)
    print('JOB', name, f0, f1, sorted(props), 'dist', round(dist, 2), 'npts', len(pts), 'lo', tuple(round(v, 2) for v in lo), 'hi', tuple(round(v, 2) for v in hi))
    if os.environ.get('QA_DEBUG'):
        scene.frame_set(f0)
        gi_ = body.vertex_groups['handL'].index
        hv_ = [v.index for v in body.data.vertices if any(g.group == gi_ and g.weight > 0.5 for g in v.groups)]
        print('DBGHAND', f0, round(float(body_np()[hv_, 2].min()), 3), 'shape', [round(k_.value, 2) for k_ in body.data.shape_keys.key_blocks] if body.data.shape_keys else None,
              'action', ad.action.name if ad.action else None)
    if QA and AVATAR:
        qa_pose.check(name, view, props, scene, arm, body, figure, cam, temp, FLOOR.location.z, f0, f1, (lambda s_: hand_grip_point(s_)) if GRIP_T.get('on') else palm, grips, QA, part=part, seated=seated)
    if os.environ.get('SAVE_BLEND'):  # diagnóstico: a cena pronta do job (avatar, ação final, props, câmera) para abrir no Blender
        scene.frame_set(f0)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.environ['SAVE_BLEND'], name + '.blend'), copy=True)
        print('SAVED', name)
    if NORENDER:
        continue
    scene.render.filepath = f'{OUT}/{name}/f_'
    if STILL:
        for q in (float(x) for x in os.environ['STILL'].split(',')):
            f = f0 + round((f1 - f0) * q)
            scene.frame_set(f)
            if os.environ.get('CAM_CLOSE'):  # diagnóstico: close na junta (bone:dist[:yaw]), ex. armL:0.9:20
                _cc = os.environ['CAM_CLOSE'].split(':')
                _tg = bone_head(_cc[0])
                _d = Matrix.Rotation(math.radians(float(_cc[2]) if len(_cc) > 2 else 0), 3, 'Z') @ d
                cam.location = _tg + _d * float(_cc[1])
                cam.rotation_euler = (_tg - cam.location).to_track_quat('-Z', 'Y').to_euler()
            scene.render.filepath = f'{OUT}/{name}/f_{f:04d}.png'
            bpy.ops.render.render(write_still=True)
    else:
        bpy.ops.render.render(animation=True)
print('DONE')
