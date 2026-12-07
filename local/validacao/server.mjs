// Validação humana local: PP × v11, um exercício por vez, salva em SQLite.
//
//   npm run validacao                         # http://localhost:3200
//   npm run validacao:export -- saida.csv     # exporta sem abrir o servidor (padrão: stdout)
//
// Variáveis: MANNEQUIN_ROOT (/mnt/e/mannequin), CATALOG_DATA, PP_COMPARE, V11_VIDEOS, VALIDACAO_DB, PORT, HOST.
import { createServer } from "node:http";
import { DatabaseSync } from "node:sqlite";
import { createReadStream, existsSync, mkdirSync, readFileSync, statSync, unlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const REPO = resolve(HERE, "../..");
const ROOT = process.env.MANNEQUIN_ROOT ?? "/mnt/e/mannequin";
const CATALOG = process.env.CATALOG_DATA ?? firstExisting(join(ROOT, "catalogo/data.js"), join(REPO, "public/catalogo/data.js"));
const COMPARE = process.env.PP_COMPARE ?? join(ROOT, "avatar_man/v11/out/compare");
const VIDEOS = process.env.V11_VIDEOS ?? join(ROOT, "avatar_man/out/videos_final");
const DB_PATH = process.env.VALIDACAO_DB ?? join(HERE, "dados/validacao.sqlite");
const PORT = Number(process.env.PORT ?? 3200);
const HOST = process.env.HOST ?? "127.0.0.1";
const ID = /^[\w-]{1,200}$/;
const MIN_MOTIVO = 3;
const MAX_MOTIVO = 4000;

function firstExisting(...paths) {
  return paths.find((p) => existsSync(p)) ?? paths[0];
}

// ---------------------------------------------------------------------------
// Catálogo (textos e PP de E:\mannequin\catalogo\data.js) + arquivos da comparação
// ---------------------------------------------------------------------------

function loadCatalog() {
  const source = readFileSync(CATALOG, "utf8");
  const data = JSON.parse(source.replace(/^\s*window\.CATALOG\s*=\s*/, "").replace(/;\s*$/, ""));
  const itens = data.items.map((i) => {
    let folhas = 0;
    while (existsSync(join(COMPARE, folhas === 0 ? `${i.id}.png` : `${i.id}_${folhas + 1}.png`))) folhas++;
    return {
      id: i.id, nome: i.nome, desc: i.desc, foco: i.foco, area: i.area, props: i.props, lote: i.lote ?? "",
      pp: (i.pp ?? []).map(({ id, nome, match, div, video }) => ({ id, nome, match, div, video })),
      situacao: [i.val_txt, i.fix?.correcao, ...(i.pend ?? [])].filter(Boolean),
      lado: existsSync(join(COMPARE, `${i.id}.mp4`)),
      v11: existsSync(join(VIDEOS, `${i.id}.mp4`)),
      folhas,
    };
  });
  itens.sort((a, b) => a.lote.localeCompare(b.lote) || a.id.localeCompare(b.id));
  return { stamp: data.stamp ?? "", itens, porId: new Map(itens.map((i) => [i.id, i])) };
}

// ---------------------------------------------------------------------------
// Banco
// ---------------------------------------------------------------------------

mkdirSync(dirname(DB_PATH), { recursive: true });
const db = new DatabaseSync(DB_PATH);
db.exec(`
  pragma journal_mode = wal;
  create table if not exists validacoes (
    job_id        text primary key,
    nome          text not null default '',
    decisao       text not null check (decisao in ('aprovado', 'reprovado')),
    motivo        text not null default '' check (length(motivo) <= ${MAX_MOTIVO}),
    revisor       text not null default '',
    criado_em     text not null,
    atualizado_em text not null,
    check (decisao <> 'reprovado' or length(trim(motivo)) >= ${MIN_MOTIVO})
  );
  -- Toda mudança fica registrada; decisao nula = validação desfeita.
  create table if not exists historico (
    id      integer primary key autoincrement,
    job_id  text not null,
    decisao text,
    motivo  text not null default '',
    revisor text not null default '',
    em      text not null
  );
  create index if not exists historico_job_idx on historico (job_id, id);
`);

const q = {
  todas: db.prepare("select job_id, decisao, motivo, revisor, criado_em, atualizado_em from validacoes"),
  uma: db.prepare("select job_id, decisao, motivo, revisor, criado_em, atualizado_em from validacoes where job_id = ?"),
  salvar: db.prepare(`
    insert into validacoes (job_id, nome, decisao, motivo, revisor, criado_em, atualizado_em)
    values (:job_id, :nome, :decisao, :motivo, :revisor, :em, :em)
    on conflict (job_id) do update set
      nome = excluded.nome, decisao = excluded.decisao, motivo = excluded.motivo,
      revisor = excluded.revisor, atualizado_em = excluded.atualizado_em`),
  apagar: db.prepare("delete from validacoes where job_id = ?"),
  historico: db.prepare("insert into historico (job_id, decisao, motivo, revisor, em) values (?, ?, ?, ?, ?)"),
  historicoDe: db.prepare("select decisao, motivo, revisor, em from historico where job_id = ? order by id desc"),
};

function validacoesPorId() {
  return Object.fromEntries(q.todas.all().map((r) => [r.job_id, r]));
}

function salvar(item, { decisao, motivo, revisor }) {
  const em = new Date().toISOString();
  db.exec("begin");
  try {
    q.salvar.run({ job_id: item.id, nome: item.nome, decisao, motivo, revisor, em });
    q.historico.run(item.id, decisao, motivo, revisor, em);
    db.exec("commit");
  } catch (error) {
    db.exec("rollback");
    throw error;
  }
  return q.uma.get(item.id);
}

function desfazer(item, revisor) {
  db.exec("begin");
  try {
    q.apagar.run(item.id);
    q.historico.run(item.id, null, "", revisor, new Date().toISOString());
    db.exec("commit");
  } catch (error) {
    db.exec("rollback");
    throw error;
  }
}

// ---------------------------------------------------------------------------
// Exportação
// ---------------------------------------------------------------------------

const COLUNAS = ["job_id", "nome", "lote", "area", "decisao", "motivo", "revisor", "atualizado_em", "pp_ids"];

function linhas(catalog, filtro = "todos") {
  const vals = validacoesPorId();
  return catalog.itens
    .map((i) => {
      const v = vals[i.id];
      return {
        job_id: i.id, nome: i.nome, lote: i.lote, area: i.area,
        decisao: v?.decisao ?? "pendente", motivo: v?.motivo ?? "", revisor: v?.revisor ?? "",
        atualizado_em: v?.atualizado_em ?? "", pp_ids: i.pp.map((p) => p.id).join(" "),
      };
    })
    .filter((r) => filtro === "todos" || r.decisao === filtro);
}

function csv(rows) {
  const cell = (v) => `"${String(v ?? "").replace(/"/g, '""')}"`;
  return "\uFEFF" + [COLUNAS.map(cell).join(","), ...rows.map((r) => COLUNAS.map((c) => cell(r[c])).join(","))].join("\r\n") + "\r\n";
}

// ---------------------------------------------------------------------------
// HTTP
// ---------------------------------------------------------------------------

function json(res, status, body) {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" });
  res.end(JSON.stringify(body));
}

function text(res, status, body) {
  res.writeHead(status, { "Content-Type": "text/plain; charset=utf-8" });
  res.end(body);
}

async function readJson(req) {
  if (!String(req.headers["content-type"] ?? "").startsWith("application/json")) return null;
  let size = 0;
  const chunks = [];
  for await (const chunk of req) {
    size += chunk.length;
    if (size > 64 * 1024) return null;
    chunks.push(chunk);
  }
  try {
    return JSON.parse(Buffer.concat(chunks).toString("utf8"));
  } catch {
    return null;
  }
}

/** Serve arquivo com suporte a Range (o <video> precisa para avançar e voltar). */
function sendFile(req, res, file, type) {
  let st;
  try {
    st = statSync(file);
  } catch {
    return text(res, 404, "Arquivo não encontrado");
  }
  const etag = `"${st.size.toString(16)}-${Math.floor(st.mtimeMs).toString(16)}"`;
  const headers = { "Content-Type": type, "Accept-Ranges": "bytes", "Cache-Control": "no-cache", ETag: etag };
  if (req.headers["if-none-match"] === etag) {
    res.writeHead(304, headers);
    return res.end();
  }
  const range = req.headers.range && /^bytes=(\d*)-(\d*)$/.exec(req.headers.range);
  let start = 0;
  let end = st.size - 1;
  let status = 200;
  if (range && (range[1] || range[2])) {
    if (range[1] === "") start = Math.max(0, st.size - Number(range[2]));
    else {
      start = Number(range[1]);
      if (range[2]) end = Math.min(Number(range[2]), st.size - 1);
    }
    if (start > end || start >= st.size) {
      res.writeHead(416, { "Content-Range": `bytes */${st.size}` });
      return res.end();
    }
    status = 206;
    headers["Content-Range"] = `bytes ${start}-${end}/${st.size}`;
  }
  headers["Content-Length"] = end - start + 1;
  res.writeHead(status, headers);
  if (req.method === "HEAD") return res.end();
  createReadStream(file, { start, end }).pipe(res);
}

function serve() {
  let catalog = loadCatalog();
  const page = join(HERE, "index.html");

  const server = createServer(async (req, res) => {
    try {
      const url = new URL(req.url, "http://localhost");
      const path = decodeURIComponent(url.pathname);
      const parts = path.split("/").filter(Boolean);
      const method = req.method;

      if (path === "/" && (method === "GET" || method === "HEAD")) {
        res.writeHead(200, { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-cache" });
        return res.end(method === "HEAD" ? undefined : readFileSync(page));
      }

      if (path === "/api/itens" && method === "GET") {
        if (url.searchParams.has("recarregar")) catalog = loadCatalog();
        return json(res, 200, { stamp: catalog.stamp, itens: catalog.itens, validacoes: validacoesPorId() });
      }

      if (parts[0] === "api" && parts[1] === "validacoes" && parts.length === 3) {
        const item = ID.test(parts[2]) && catalog.porId.get(parts[2]);
        if (!item) return json(res, 404, { erro: "Exercício não encontrado." });
        if (method === "GET") return json(res, 200, { atual: q.uma.get(item.id) ?? null, historico: q.historicoDe.all(item.id) });
        const body = await readJson(req);
        if (!body) return json(res, 400, { erro: "Envie JSON." });
        const revisor = typeof body.revisor === "string" ? body.revisor.trim().slice(0, 100) : "";
        if (method === "DELETE") {
          desfazer(item, revisor);
          return json(res, 200, { atual: null });
        }
        if (method === "PUT") {
          const decisao = body.decisao;
          const motivo = typeof body.motivo === "string" ? body.motivo.trim() : "";
          if (decisao !== "aprovado" && decisao !== "reprovado") return json(res, 400, { erro: "Escolha aprovado ou reprovado." });
          if (decisao === "reprovado" && motivo.length < MIN_MOTIVO) return json(res, 400, { erro: "Escreva por que foi reprovado." });
          if (motivo.length > MAX_MOTIVO) return json(res, 400, { erro: `O motivo pode ter até ${MAX_MOTIVO} caracteres.` });
          return json(res, 200, { atual: salvar(item, { decisao, motivo, revisor }) });
        }
        return json(res, 405, { erro: "Método não suportado." });
      }

      if (path === "/export.csv" || path === "/export.json") {
        const filtro = ["aprovado", "reprovado", "pendente"].includes(url.searchParams.get("decisao")) ? url.searchParams.get("decisao") : "todos";
        const rows = linhas(catalog, filtro);
        const nome = `validacao_pp_v11_${filtro}_${new Date().toISOString().slice(0, 10)}`;
        if (path.endsWith(".csv")) {
          res.writeHead(200, { "Content-Type": "text/csv; charset=utf-8", "Content-Disposition": `attachment; filename="${nome}.csv"` });
          return res.end(csv(rows));
        }
        res.writeHead(200, { "Content-Type": "application/json; charset=utf-8", "Content-Disposition": `attachment; filename="${nome}.json"` });
        return res.end(JSON.stringify(rows, null, 1));
      }

      if (path === "/export.sqlite") {
        // Cópia consistente do banco (inclui o histórico), sem parar o servidor.
        const tmp = join(tmpdir(), `validacao-${process.pid}-${Date.now()}.sqlite`);
        db.exec(`vacuum into '${tmp.replace(/'/g, "''")}'`);
        const data = readFileSync(tmp);
        unlinkSync(tmp);
        res.writeHead(200, {
          "Content-Type": "application/vnd.sqlite3",
          "Content-Disposition": `attachment; filename="validacao_pp_v11_${new Date().toISOString().slice(0, 10)}.sqlite"`,
          "Content-Length": data.length,
        });
        return res.end(data);
      }

      if ((method === "GET" || method === "HEAD") && parts[0] === "midia" && parts.length === 3) {
        const [, tipo, arquivo] = parts;
        const m = /^([\w-]{1,200}?)(_\d+)?\.(mp4|png)$/.exec(arquivo);
        if (!m || !catalog.porId.has(m[1])) return text(res, 404, "Não encontrado");
        if (tipo === "lado" && m[3] === "mp4" && !m[2]) return sendFile(req, res, join(COMPARE, arquivo), "video/mp4");
        if (tipo === "folha" && m[3] === "png") return sendFile(req, res, join(COMPARE, arquivo), "image/png");
        if (tipo === "v11" && m[3] === "mp4" && !m[2]) return sendFile(req, res, join(VIDEOS, arquivo), "video/mp4");
        return text(res, 404, "Não encontrado");
      }

      return text(res, 404, "Não encontrado");
    } catch (error) {
      console.error(error);
      if (!res.headersSent) json(res, 500, { erro: "Erro no servidor. Veja o terminal." });
      else res.end();
    }
  });

  server.listen(PORT, HOST, () => {
    const v = Object.keys(validacoesPorId()).length;
    console.log(`Validação PP × v11: http://localhost:${PORT}`);
    console.log(`  ${catalog.itens.length} exercícios (dados de ${catalog.stamp}), ${v} já validados`);
    console.log(`  banco: ${DB_PATH}`);
    console.log(`  lado a lado: ${COMPARE}`);
    console.log(`  vídeos v11: ${VIDEOS}`);
  });
}

// ---------------------------------------------------------------------------

const [cmd, arg] = process.argv.slice(2);
if (cmd === "export") {
  const out = csv(linhas(loadCatalog()));
  if (arg) {
    writeFileSync(arg, out);
    console.error(`Exportado para ${arg}`);
  } else process.stdout.write(out);
} else if (!cmd) {
  serve();
} else {
  console.error("Uso: server.mjs            (abre o servidor)\n     server.mjs export [arquivo.csv]");
  process.exit(1);
}
