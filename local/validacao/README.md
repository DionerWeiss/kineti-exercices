# Validação PP × v11 (local, SQLite)

Página para validar os 688 vídeos da v11 um por um, comparando cada um com o PocketPhysio. Para cada exercício você marca **Aprovado** ou **Reprovado** e escreve o porquê, que é obrigatório quando reprova. Tudo fica num arquivo SQLite. Não precisa de Supabase, R2 nem login.

```bash
npm run validacao                              # abra http://localhost:3200
npm run validacao:export -- validacao.csv      # exporta sem abrir o servidor
```

## Tela

- **PP × v11**: o vídeo lado a lado do `pp_compare.py`, com o PP à esquerda, no ritmo do nosso ciclo. 27 exercícios não têm vídeo do PP. Para esses, a página abre **Só v11**.
- **Só v11**: o vídeo entregue.
- **Folha**: quadros de início, pico e retorno de cada id do PP, com a nossa linha embaixo.
- Embaixo do vídeo ficam Aprovado/Reprovado, o campo **Por quê?** e **Salvar e próximo**. Depois de salvar, a página passa para o próximo exercício da lista. Com o filtro **Pendentes**, a lista mostra só o que falta.
- Atalhos: `A` aprova, `R` reprova (e põe o cursor no motivo), `Ctrl+Enter` salva, `←`/`→` trocam de exercício, `espaço` pausa o vídeo e `V` troca a visualização.
- **Seu nome** fica salvo no navegador e vai para cada validação.
- **Voltar para pendente** desfaz a validação. O histórico guarda a mudança.

## Exportar

Use o menu **Exportar** da página ou `npm run validacao:export`.

| Formato | Conteúdo |
| --- | --- |
| CSV | `job_id, nome, lote, area, decisao, motivo, revisor, atualizado_em, pp_ids`. Pode ser todos, só reprovados ou só aprovados. Tem BOM UTF-8 para o Excel abrir os acentos. |
| JSON | As mesmas colunas. |
| SQLite | Cópia consistente do banco, com o histórico, feita com `VACUUM INTO`. |

## Banco

O banco fica em `local/validacao/dados/validacao.sqlite`, fora do git. Faça backup copiando esse arquivo ou usando a exportação SQLite.

- `validacoes`: uma linha por exercício validado (`job_id`, `nome`, `decisao`, `motivo`, `revisor`, `criado_em`, `atualizado_em`). Uma check constraint impede salvar `reprovado` com motivo de menos de 3 caracteres.
- `historico`: guarda toda mudança. Quando `decisao` é nula, a validação foi desfeita.

```bash
sqlite3 local/validacao/dados/validacao.sqlite "select job_id, motivo from validacoes where decisao = 'reprovado'"
```

## De onde vêm os dados

| Variável | Padrão | O quê |
| --- | --- | --- |
| `MANNEQUIN_ROOT` | `/mnt/e/mannequin` | Base dos caminhos abaixo |
| `CATALOG_DATA` | `$MANNEQUIN_ROOT/catalogo/data.js` (ou `public/catalogo/data.js`) | Nomes, textos, lote e ids do PP |
| `PP_COMPARE` | `$MANNEQUIN_ROOT/avatar_man/v11/out/compare` | Lado a lado (`<job>.mp4`) e folhas (`<job>.png`) |
| `V11_VIDEOS` | `$MANNEQUIN_ROOT/avatar_man/out/videos_final` | Vídeos entregues |
| `VALIDACAO_DB` | `local/validacao/dados/validacao.sqlite` | Banco |
| `PORT` / `HOST` | `3200` / `127.0.0.1` | Use `HOST=0.0.0.0` para abrir na rede local |

Depois de regerar comparações ou o catálogo, recarregue o servidor ou chame `/api/itens?recarregar`. Para regerar uma comparação:

```bash
V=/mnt/e/mannequin/avatar_man/v11
MANNEQUIN_OUT=$V/final MANNEQUIN_VIDEOS=$V/videos PP_COMPARE=$V/out/compare \
  uv run -q --no-project --with numpy python3 tool/mannequin/pp_compare.py compare <jobs>
```

Usa o `node:sqlite` do Node 22.13 ou mais novo. O npm script esconde o aviso de recurso experimental.
