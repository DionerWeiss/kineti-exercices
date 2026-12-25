-- Aprovar ou reprovar cada vídeo do catálogo. Nulo = ainda sem avaliação; reprovar exige nota.
alter table public.catalog_reviews
  add column status text check (status in ('approved', 'rejected')),
  add constraint catalog_reviews_rejected_needs_note check (status <> 'rejected' or length(btrim(note)) >= 3);
