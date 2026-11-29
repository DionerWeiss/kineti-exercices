"""restore_meta.py: devolve aos moves do worktree os campos de texto/vista que a sobreposição da v10 (e as cópias dos
agentes) perderam, a partir da cópia de referência do main ($KINETI_OPS/main_moves_ref). Só campos ausentes; nunca keys/ground."""
import json
import kpaths
META = ('en', 'amount_en', 'steps_en', 'he', 'amount', 'steps', 'view')
def restore():
    n = 0
    for fn in ('kineti_moves.json', 'deskbreak_moves.json'):
        ref = {e['id']: e for e in json.load(open(f'{kpaths.S}/main_moves_ref/{fn}', encoding='utf-8'))['exercises']}
        p = f'{kpaths.M}/{fn}'
        doc = json.load(open(p, encoding='utf-8'))
        for i, e in enumerate(doc['exercises']):
            r = ref.get(e['id'])
            add = {k: r[k] for k in META if r and k in r and k not in e}
            if add:  # mesma ordem de chaves do main
                doc['exercises'][i] = {k: (e[k] if k in e else r[k]) for k in r if k in e or k in add} | {k: v for k, v in e.items() if k not in r}
                n += 1
        open(p, 'w', encoding='utf-8').write(json.dumps(doc, ensure_ascii=False, indent=1))
    print('restore_meta: moves com campos restaurados', n)
if __name__ == '__main__':
    restore()
