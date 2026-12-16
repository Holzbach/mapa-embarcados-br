"use strict";

const form = document.querySelector("#filtros");
const cards = [...document.querySelectorAll("#lista article")];
const field = id => document.getElementById(id);
const normalize = text => text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
const entries = cards.map(card => ({
  card,
  ufs: JSON.parse(card.dataset.ufs),
  setores: JSON.parse(card.dataset.setores),
  tipo: card.dataset.tipo,
  words: normalize([...card.querySelectorAll("p, h3, li")].map(el => el.textContent).join(" "))
    .split(/[^\p{L}\p{N}+#]+/u).filter(Boolean)
}));

function options(id, values) {
  for (const value of [...new Set(values)].sort((a, b) => a.localeCompare(b, "pt-BR"))) {
    field(id).add(new Option(value, value));
  }
}
options("uf", entries.flatMap(item => item.ufs));
options("setor", entries.flatMap(item => item.setores));
options("tipo", entries.flatMap(item => item.tipo === "Ambos"
  ? ["Ambos", "Produto próprio", "Projetos para terceiros"] : [item.tipo]));

function filter() {
  const terms = normalize(field("busca").value).split(/[^\p{L}\p{N}+#]+/u).filter(Boolean);
  const uf = field("uf").value;
  const sector = field("setor").value;
  const type = field("tipo").value;
  let count = 0;
  for (const entry of entries) {
    const found = terms.every(term => entry.words.some(word =>
      term.length <= 3 ? word === term : word.startsWith(term)));
    const visible = found && (!uf || entry.ufs.includes(uf)) &&
      (!sector || entry.setores.includes(sector)) &&
      (!type || type === entry.tipo || (entry.tipo === "Ambos" &&
        ["Produto próprio", "Projetos para terceiros"].includes(type)));
    entry.card.hidden = !visible;
    if (visible) count++;
  }
  field("resultado").textContent = count === 1 ? "1 empresa encontrada" : count + " empresas encontradas";
  field("vazio").hidden = count > 0;
}
form.addEventListener("input", filter);
form.addEventListener("reset", () => requestAnimationFrame(filter));
form.addEventListener("submit", event => event.preventDefault());
form.hidden = false;
filter();

// No domínio padrão do Pages, o endereço identifica o dono e o repositório.
// Em uma cópia local, os links apontam para as instruções incluídas na página.
if (location.hostname.endsWith(".github.io")) {
  const owner = location.hostname.split(".")[0];
  const repo = location.pathname.split("/").filter(Boolean)[0];
  const project = !repo || repo === "index.html" ? location.hostname : repo;
  for (const link of document.querySelectorAll("[data-form]")) {
    link.href = "https://github.com/" + encodeURIComponent(owner) + "/" +
      encodeURIComponent(project) + "/issues/new?template=" + link.dataset.form + ".yml";
  }
}
