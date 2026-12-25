"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { StatusBadge } from "@/components/status-badge";

type Item = {
  id: string; nome: string; desc: string; foco: string; area: string; props: string;
  pp: { id: string; nome: string }[];
};
type Status = "approved" | "rejected" | null;
type Review = { note: string; status: Status };

const MIN_REASON = 3;
const empty: Review = { note: "", status: null };
const field = "min-h-11 rounded-lg border border-border bg-surface px-3 py-2 text-base sm:text-sm"; // 16 px no celular: menor que isso o iOS dá zoom ao focar
const button = "min-h-11 rounded-lg border border-border bg-surface px-4 py-2 text-sm font-medium hover:border-brand disabled:opacity-50";
const normalize = (value: string) => value.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();

export function Catalog({ items, stamp }: { items: Item[]; stamp: string }) {
  const [query, setQuery] = useState("");
  const [area, setArea] = useState("");
  const [filter, setFilter] = useState("");
  const [selected, setSelected] = useState(items[0]?.id ?? "");
  const [saved, setSaved] = useState<Record<string, Review>>({});
  const [notes, setNotes] = useState<Record<string, string>>({}); // notas digitadas, salvas ou não
  const [loadState, setLoadState] = useState<"loading" | "ready" | "error">("loading");
  const [message, setMessage] = useState<{ id: string; text: string; error?: boolean } | null>(null);
  const [saving, setSaving] = useState(false);
  const [speed, setSpeed] = useState(1);
  const [listOpen, setListOpen] = useState(false); // só em telas pequenas; no desktop a lista fica sempre visível
  const [videoError, setVideoError] = useState("");
  const video = useRef<HTMLVideoElement>(null);
  const noteField = useRef<HTMLTextAreaElement>(null);
  const heading = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    const controller = new AbortController();
    fetch("/api/catalogo/avaliacoes", { signal: controller.signal }).then(async (response) => {
      if (!response.ok) throw new Error();
      const rows: { exercise_id: string; note: string; status: Status }[] = await response.json();
      setSaved(Object.fromEntries(rows.map((row) => [row.exercise_id, { note: row.note, status: row.status }])));
      setNotes(Object.fromEntries(rows.map((row) => [row.exercise_id, row.note])));
      setLoadState("ready");
    }).catch((error) => { if (error.name !== "AbortError") setLoadState("error"); });
    return () => controller.abort();
  }, []);

  useEffect(() => {
    const onBeforeUnload = (event: BeforeUnloadEvent) => {
      if (Object.keys(notes).some((id) => notes[id] !== (saved[id]?.note ?? ""))) event.preventDefault();
    };
    window.addEventListener("beforeunload", onBeforeUnload);
    return () => window.removeEventListener("beforeunload", onBeforeUnload);
  }, [notes, saved]);

  const areas = useMemo(() => [...new Set(items.map((item) => item.area).filter(Boolean))].sort(), [items]);
  const filtered = useMemo(() => {
    const words = normalize(query).trim().split(/\s+/);
    return items.filter((item) => {
      const text = normalize([item.nome, item.id, item.desc, ...item.pp.flatMap((p) => [p.nome, p.id])].join(" "));
      const review = saved[item.id] ?? empty;
      if (!words.every((word) => text.includes(word))) return false;
      if (area && item.area !== area) return false;
      if (filter === "pending") return !review.status;
      if (filter === "notes") return !!review.note.trim();
      return !filter || review.status === filter;
    });
  }, [items, query, area, filter, saved]);
  const totals = useMemo(() => {
    const count = (status: Status) => items.filter((item) => (saved[item.id]?.status ?? null) === status).length;
    return { approved: count("approved"), rejected: count("rejected"), pending: count(null) };
  }, [items, saved]);

  const position = items.findIndex((entry) => entry.id === selected);
  const item = items[position];
  // Ao avaliar, o vídeo pode sair do filtro: anterior e próximo seguem a ordem do catálogo, não a posição na lista.
  const order = useMemo(() => new Map(items.map((entry, index) => [entry.id, index])), [items]);
  const previous = filtered.findLast((entry) => order.get(entry.id)! < position);
  const next = filtered.find((entry) => order.get(entry.id)! > position);
  const selectedIndex = filtered.findIndex((entry) => entry.id === selected);
  const review = saved[selected] ?? empty;
  const note = notes[selected] ?? "";
  const dirty = note !== review.note;
  const disabled = loadState !== "ready" || saving;
  const otherNames = item ? [...new Set(item.pp.map((p) => p.nome))].filter((name) => name && name !== item.nome) : [];

  function open(id: string, focus = false) {
    setSelected(id); setMessage(null); setVideoError(""); setListOpen(false);
    if (focus) heading.current?.focus();
  }
  async function save(status: Status, done: string) {
    const id = selected;
    if (status === "rejected" && note.trim().length < MIN_REASON) {
      setMessage({ id, text: "Escreva nas notas o motivo da reprovação.", error: true });
      noteField.current?.focus();
      return;
    }
    setSaving(true); setMessage({ id, text: "Salvando…" });
    try {
      const response = await fetch("/api/catalogo/avaliacoes", { method: "PUT", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ exercise_id: id, note, status }) });
      if (!response.ok) throw new Error();
      setSaved((current) => ({ ...current, [id]: { note, status } }));
      setMessage({ id, text: done });
    } catch { setMessage({ id, text: "Não foi possível salvar. Tente novamente.", error: true }); }
    finally { setSaving(false); }
  }

  return <div className="space-y-5">
    <div>
      <h1 className="text-2xl font-semibold">Catálogo de exercícios</h1>
      <p className="mt-1 text-sm text-muted">Assista a cada vídeo e aprove ou reprove. Vídeos atualizados em {stamp}.</p>
      {loadState === "ready" && <p className="mt-2 text-sm"><span className="font-medium text-approve">{totals.approved} aprovados</span> · <span className="font-medium text-reject">{totals.rejected} reprovados</span> · {totals.pending} sem avaliação</p>}
      {loadState === "loading" && <p className="mt-2 text-sm text-muted" role="status">Carregando avaliações…</p>}
      {loadState === "error" && <p className="mt-2 text-sm text-reject" role="alert">Não foi possível carregar suas avaliações. Recarregue a página para avaliar.</p>}
    </div>
    <div className="grid grid-cols-2 gap-2 sm:flex">
      <input className={`${field} col-span-2 min-w-0 sm:flex-1`} type="search" placeholder="Buscar exercício ou ID" aria-label="Buscar exercício" value={query} onChange={(e) => { setQuery(e.target.value); setListOpen(true); }} />
      <select className={`${field} min-w-0`} aria-label="Área" value={area} onChange={(e) => { setArea(e.target.value); setListOpen(true); }}><option value="">Todas as áreas</option>{areas.map((value) => <option key={value}>{value}</option>)}</select>
      <select className={`${field} min-w-0`} aria-label="Avaliação" value={filter} onChange={(e) => { setFilter(e.target.value); setListOpen(true); }}>
        <option value="">Avaliação</option><option value="pending">Sem avaliação</option><option value="approved">Aprovados</option><option value="rejected">Reprovados</option><option value="notes">Com nota</option>
      </select>
    </div>
    <div className="grid grid-cols-[minmax(0,1fr)] items-start gap-4 lg:grid-cols-[260px_minmax(0,1fr)]">
      <aside className="overflow-hidden rounded-xl border border-border bg-surface">
        <button type="button" className="flex min-h-11 w-full items-center justify-between gap-2 px-3 py-2 text-left text-sm font-medium lg:hidden" aria-expanded={listOpen} aria-controls="lista-exercicios" onClick={() => setListOpen(!listOpen)}><span>Escolher exercício <span className="font-normal text-muted">({filtered.length} de {items.length})</span></span><span aria-hidden="true">{listOpen ? "▲" : "▼"}</span></button>
        <p className="hidden border-b border-border px-3 py-2 text-xs text-muted lg:block">{filtered.length} de {items.length} vídeos</p>
        <div id="lista-exercicios" className={`max-h-[50vh] overflow-y-auto border-t border-border lg:block lg:max-h-[75vh] lg:border-t-0 ${listOpen ? "" : "hidden"}`}>
          {filtered.length === 0 && <p className="p-4 text-sm text-muted">Nenhum exercício encontrado. Ajuste a busca ou os filtros.</p>}
          {filtered.map((entry) => {
            const entryReview = saved[entry.id];
            return <button key={entry.id} type="button" onClick={() => open(entry.id)} aria-current={entry.id === selected ? "true" : undefined} className={`block w-full border-b border-border px-3 py-3 text-left text-sm hover:bg-brand-soft ${entry.id === selected ? "bg-brand-soft text-brand" : ""}`}>
              <span className="block font-medium">{entry.nome}</span>
              {(entryReview?.status || entryReview?.note.trim()) && <span className="mt-1 flex items-center gap-2 text-xs text-muted">{entryReview.status && <StatusBadge state={entryReview.status} />}{entryReview.note.trim() && "com nota"}</span>}
            </button>;
          })}
        </div>
      </aside>
      {item ? <div className="min-w-0 space-y-4">
        <div className="flex flex-wrap items-start justify-between gap-2">
          <div className="min-w-0">
            <h2 ref={heading} tabIndex={-1} className="scroll-mt-32 text-xl font-semibold">{item.nome}</h2>
            <p className="mt-1 break-all font-mono text-xs text-muted">{item.id}</p>
          </div>
          {loadState === "ready" && <StatusBadge state={review.status ?? "pending"} />}
        </div>
        <div className="overflow-hidden rounded-xl border border-border bg-surface">
          <div className="flex aspect-video items-center justify-center bg-ink text-sm text-white/70">
            {videoError === item.id ? <p role="alert">Não foi possível carregar o vídeo.</p>
              : <video key={item.id} ref={video} className="h-full w-full object-contain" src={`/api/catalogo/video/personagem2/${encodeURIComponent(item.id)}`} aria-label={`Vídeo: ${item.nome}`} controls muted loop playsInline autoPlay preload="auto" onLoadedMetadata={(e) => { e.currentTarget.playbackRate = speed; }} onError={() => setVideoError(item.id)} />}
          </div>
          <label className="flex items-center gap-2 px-4 py-2 text-sm text-muted">Velocidade
            <select className={field} value={speed} onChange={(e) => { const value = Number(e.target.value); setSpeed(value); if (video.current) video.current.playbackRate = value; }}>{[0.5, 0.75, 1, 1.25, 1.5, 2].map((value) => <option key={value} value={value}>{value}×</option>)}</select>
          </label>
        </div>
        <div className="grid items-start gap-4 md:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2">
          <section className="rounded-xl border border-border bg-surface p-4">
            <h3 className="font-semibold">Descrição</h3>
            <p className="mt-2 text-sm">{item.desc || "Sem descrição."}</p>
            <dl className="mt-3 space-y-1 text-sm">
              <div><dt className="inline font-medium">Foco: </dt><dd className="inline">{item.foco || "—"}</dd></div>
              <div><dt className="inline font-medium">Área: </dt><dd className="inline">{item.area || "—"}</dd></div>
              <div><dt className="inline font-medium">Acessórios: </dt><dd className="inline">{item.props || "—"}</dd></div>
            </dl>
            {otherNames.length > 0 && <div className="mt-3 border-t border-border pt-3 text-sm text-muted"><p className="font-medium text-foreground">Este vídeo também atende</p><ul className="mt-1 list-disc space-y-0.5 pl-5">{otherNames.map((name) => <li key={name}>{name}</li>)}</ul></div>}
          </section>
          <section className="rounded-xl border border-border bg-surface p-4">
            <h3 className="font-semibold">Sua avaliação</h3>
            <label className="mt-2 block text-sm font-medium" htmlFor="note">Notas</label>
            <textarea ref={noteField} id="note" className={`${field} mt-1 min-h-28 w-full`} value={note} maxLength={10000} onChange={(e) => { setNotes((current) => ({ ...current, [selected]: e.target.value })); setMessage(null); }} disabled={loadState !== "ready"} aria-describedby="note-help" placeholder="Anote o que precisa mudar" />
            <p id="note-help" className="mt-1 text-xs text-muted">Obrigatória para reprovar, opcional para aprovar.</p>
            <div className="mt-3 grid grid-cols-2 gap-2 sm:flex sm:flex-wrap">
              <button type="button" aria-pressed={review.status === "approved"} className="min-h-11 rounded-lg bg-approve px-5 py-2 text-sm font-medium text-white hover:opacity-90 disabled:opacity-50" onClick={() => save("approved", "Vídeo aprovado.")} disabled={disabled || (review.status === "approved" && !dirty)}>{review.status === "approved" && !dirty ? "Aprovado" : "Aprovar"}</button>
              <button type="button" aria-pressed={review.status === "rejected"} className="min-h-11 rounded-lg bg-reject px-5 py-2 text-sm font-medium text-white hover:opacity-90 disabled:opacity-50" onClick={() => save("rejected", "Vídeo reprovado.")} disabled={disabled || (review.status === "rejected" && !dirty)}>{review.status === "rejected" && !dirty ? "Reprovado" : "Reprovar"}</button>
              {dirty && <button type="button" className={`${button} col-span-2`} onClick={() => save(review.status, "Nota salva.")} disabled={disabled}>Salvar só a nota</button>}
              {review.status && !dirty && <button type="button" className="col-span-2 min-h-11 rounded-lg px-3 py-2 text-sm text-muted hover:bg-surface-muted disabled:opacity-50" onClick={() => save(null, "Avaliação desfeita.")} disabled={disabled}>Desfazer avaliação</button>}
            </div>
            <p className={`mt-2 min-h-5 text-sm ${message?.error && message.id === selected ? "text-reject" : "text-muted"}`} role="status">{message?.id === selected ? message.text : dirty ? "Nota não salva" : ""}</p>
          </section>
        </div>
        <nav aria-label="Navegação entre exercícios" className="flex items-center justify-between gap-3 border-t border-border pt-4">
          <button type="button" className={button} disabled={!previous} onClick={() => previous && open(previous.id, true)}>Anterior</button>
          <span className="text-center text-sm text-muted">{selectedIndex >= 0 ? `${selectedIndex + 1} de ${filtered.length}` : "Fora do filtro atual"}</span>
          <button type="button" className={button} disabled={!next} onClick={() => next && open(next.id, true)}>Próximo</button>
        </nav>
      </div> : <p className="text-sm text-muted">Nenhum exercício disponível.</p>}
    </div>
  </div>;
}
