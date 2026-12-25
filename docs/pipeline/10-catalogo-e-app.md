# 10 · Catálogo comparativo e app

## Catálogo local (`E:\mannequin\catalogo`)

```bash
python3 tool/mannequin/compare_catalog.py      # -> E:\mannequin\catalogo\index.html + data.js
```

- Põe lado a lado, por exercício: PocketPhysio, manequim antigo, Lottie e render 3D. Tem sincronia, filtros e notas exportáveis em CSV.
- Os vídeos não são copiados. A página usa caminhos relativos: `../pocketphysio_ref/<pp>.mp4`, `../videos/<job>.mp4`, `../puppet2d/final/<job>.mp4` e `../avatar_man/out/videos_final/<job>.mp4`.
- Textos de `tool/mannequin/catalog.json`. Situação de `final/validation`, `final/pp_review`, `final/visual_review`, `fix/lote_*/report.json`, `pp_removed.json`, `puppet2d/final/manifest.json` e da lista de pendências.
- Rode de novo depois de cada re-render, regeração de Lottie ou revisão.
- **Entrega v11 (29/11):** os vídeos 3D da v11 estão em `avatar_man/out/videos_final` (os da v9 em `videos_final_v9_20261129`) e a lib em `exercises_final.blend` (v9 em `exercises_final_v9_20261129.blend`). A situação vem da rodada v11:
  ```bash
  V=/mnt/e/mannequin/avatar_man/v11
  KINETI_FINAL=$V/final KINETI_FIX=$V/fix CATALOG_PP_REVIEW=/mnt/e/mannequin/avatar_man/final/pp_review \
  CATALOG_FIX_EXTRA=$V/fix/rev688/fx/report.json PENDENTES=$V/ops/pendentes_final.txt python3 tool/mannequin/compare_catalog.py
  ```

**Badge de situação:** mostra `fix.status`, o status do **último `report.json` de correção em ordem alfabética** que cita o job, e não o veredito final de `final/review_notes.json`. Por isso ~12 jobs aparecem como "não corrigido" e estão ok ou corrigidos no veredito final. O dono do projeto preferiu não mudar isso (15/11). Para saber o estado real, use `review.csv` / `pendentes_final.json`.

## Validação local PP × v11 (`local/validacao`)

`npm run validacao` abre em `http://localhost:3200` uma página para validar os vídeos um por um. Ela mostra o lado a lado do `pp_compare.py` (`avatar_man/v11/out/compare`) e tem Aprovado/Reprovado com o porquê. Salva em SQLite (`local/validacao/dados/validacao.sqlite`, fora do git) e exporta CSV, JSON e o próprio banco. Detalhes em [`local/validacao/README.md`](../../local/validacao/README.md).

## App Next.js (raiz do repo)

Configuração completa no [README da raiz](../../README.md). Pontos principais:

- **Revisão por upload** (`/exercicios`, `/upload`):
  - exercícios do PP que os vídeos atendem (1.223 exercícios para 688 vídeos), com versões por upload no R2;
  - aprovar ou reprovar (motivo obrigatório);
  - só convidados (Supabase Auth);
  - `npm run seed` importa o catálogo, e `--videos` sobe os MP4 (idempotente).
- **Catálogo** (`/catalogo`):
  - um vídeo aprovado por vez, sem comparação (25/12), com descrição, notas, Aprovar e Reprovar (reprovar exige nota);
  - uma linha por vídeo: os exercícios do PP que usam o mesmo vídeo ficam em "Este vídeo também atende";
  - avaliação por usuário na tabela `catalog_reviews` (`status` e `note`, RLS por usuário; migrações `20261115000000_catalog_reviews.sql` e `20261225000000_catalog_review_status.sql`). A coluna `choice` é da comparação antiga e ficou só como histórico;
  - API em `app/api/catalogo/avaliacoes/route.ts`.
- **Personagem v2 aprovado (07/12):** o `compare_catalog.py` marca com `v2: <pasta>` todo job que tem `E:\mannequin\kineti_personagem_v2\<pasta>\approved\<job>.mp4`. Nesses:
  - o `upload-catalog.mjs` sobe o vídeo para `personagem_v2/<job>.mp4` no R2 (nada é sobrescrito em `v10/` nem em `catalogo/render3d/`);
  - a página abre esse vídeo pela rota `/api/catalogo/video/personagem2/<job>`;
  - o `sync-catalog.mjs` grava no `catalogo.json` **somente** os vídeos com `v2`, um registro por vídeo (pedido do dono do projeto: o catálogo do app mostra só os aprovados, e só o vídeo aprovado). O catálogo local em `E:\mannequin\catalogo` continua completo.
  - Para publicar novos aprovados: mover para `approved`, rodar o `compare_catalog.py` (comando da v11 acima) e os quatro comandos abaixo.
- **Atualizar o catálogo do app** depois de regenerar o local:
  ```bash
  cp /mnt/e/mannequin/catalogo/data.js public/catalogo/data.js
  node scripts/sync-catalog.mjs                                    # -> app/(app)/catalogo/catalogo.json
  node --env-file=.env.local scripts/upload-catalog.mjs --aprovados --dry-run  # vídeos para o R2 (CATALOG_VIDEO_ROOT, padrão /mnt/e/mannequin)
  node --env-file=.env.local scripts/upload-catalog.mjs --aprovados
  ```
  `public/catalogo/index.html` é uma cópia adaptada a `/api/catalogo`. Mudanças no `compare_catalog.html` não chegam lá sozinhas.
- Next.js 16 com mudanças que quebram compatibilidade. Leia `node_modules/next/dist/docs/` antes de mexer no app (veja `AGENTS.md`).

## Textos em português

- `tool/mannequin/texts_pt.json`: `{slug: [nome, descrição, foco, área]}`, escritos à mão. A descrição segue o que o vídeo mostra.
- `python3 tool/mannequin/catalog.py` gera `tool/mannequin/catalog.json`. Os exercícios que já existem na biblioteca Kineti copiam os textos dela.

## Licenças

- desk-break: MIT. Inclua o aviso de `build/desk-break/LICENSE` na tela de licenças do app ao distribuir vídeos ou o modelo.
- Bonecos Dinh: Lottie Simple License.
- Nunca remova marca d'água de vídeo de terceiros. Os vídeos do PP são só referência interna.
