// Atualiza os dados do catálogo Next.js depois de copiar o data.js gerado.
// Uma entrada por vídeo aprovado (campo v2 do data.js), com o nome e a descrição do que o vídeo mostra. Os nomes do
// PocketPhysio atendidos pelo mesmo vídeo vão em `pp`; antes cada um virava uma linha e o vídeo aparecia repetido.
import { readFile, writeFile } from "node:fs/promises";
const source = await readFile("public/catalogo/data.js", "utf8");
const catalog = JSON.parse(source.replace(/^window\.CATALOG=/, "").replace(/;\s*$/, ""));
const sourceVideos = JSON.parse(await readFile("tool/mannequin/catalog.json", "utf8")).exercises;
const linkedIds = new Map(sourceVideos.map((video) => [video.slug, new Set(video.pocketphysio)]));
const items = catalog.items.filter((item) => item.v2).map(({ id, nome, desc, foco, area, props, pp }) => {
  const linked = linkedIds.get(id);
  if (!linked) throw new Error(`Vídeo ausente do catálogo de origem: ${id}`);
  const refs = pp.filter((reference) => linked.has(reference.id)).map((reference) => ({ id: reference.id, nome: reference.nome.trim() }));
  return { id, nome, desc, foco, area, props, pp: refs };
});
for (const field of ["id", "nome"]) {
  if (new Set(items.map((item) => item[field])).size !== items.length) throw new Error(`Catálogo com ${field} repetido`);
}
await writeFile("app/(app)/catalogo/catalogo.json", JSON.stringify({ stamp: catalog.stamp, items }));
console.log(`${items.length} vídeos aprovados no catálogo.`);
