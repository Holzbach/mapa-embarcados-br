"""Valida as fichas e gera o catálogo do README e do GitHub Pages."""
import argparse
import json
import re
import sys
import unicodedata
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
UFS = set("AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO".split())
TIPOS = {"Produto próprio", "Projetos para terceiros", "Ambos"}
CAMPOS = {"nome", "unidades", "atuacao", "setores", "resumo", "tecnologias", "fontes", "revisado_em"}


def normalizar(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.casefold())
                   if not unicodedata.combining(c))


def conferir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def texto(valor):
    return isinstance(valor, str) and bool(valor.strip()) and valor == valor.strip() and len(valor.splitlines()) == 1


def validar(ficha):
    conferir(isinstance(ficha, dict) and set(ficha) == CAMPOS, "campos ausentes ou desconhecidos")
    for campo in ("nome", "resumo", "atuacao", "revisado_em"):
        conferir(texto(ficha[campo]), f"revise {campo}")
    conferir(ficha["atuacao"] in TIPOS, "tipo de atuação inválido")
    data = date.fromisoformat(ficha["revisado_em"])
    conferir(data.isoformat() == ficha["revisado_em"] and data <= date.today(), "revise a data")
    unidades = ficha["unidades"]
    conferir(isinstance(unidades, list) and unidades, "informe uma unidade")
    locais = set()
    for u in unidades:
        conferir(isinstance(u, dict) and set(u) == {"cidade", "uf"}, "revise a unidade")
        conferir(texto(u["cidade"]) and texto(u["uf"]) and u["uf"] in UFS, "revise cidade e UF")
        chave = (normalizar(u["cidade"]), u["uf"])
        conferir(chave not in locais, "unidade repetida")
        locais.add(chave)
    for campo in ("setores", "tecnologias", "fontes"):
        valores = ficha[campo]
        conferir(isinstance(valores, list) and all(map(texto, valores)), f"revise {campo}")
        conferir(len(set(map(normalizar, valores))) == len(valores), f"valor repetido em {campo}")
    conferir(ficha["fontes"], "informe uma fonte")
    for link in ficha["fontes"]:
        url = urlsplit(link)
        conferir(url.scheme in {"http", "https"} and url.hostname and not any(c.isspace() for c in link),
                 "fonte precisa ser uma URL HTTP(S)")


def carregar():
    fichas = {}
    nomes = set()
    for path in sorted((ROOT / "empresas").glob("*.json")):
        try:
            conferir(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", path.stem), "nome de arquivo inválido")
            ficha = json.loads(path.read_text(encoding="utf-8"))
            validar(ficha)
            nome = normalizar(ficha["nome"])
            conferir(nome not in nomes, "empresa já cadastrada")
            nomes.add(nome)
            fichas[path.stem] = ficha
        except (ValueError, TypeError) as erro:
            raise ValueError(f"{path.name} — {erro}") from erro
    return sorted(fichas.items(), key=lambda item: normalizar(item[1]["nome"]))


def locais(ficha):
    return [f"{u['cidade']}/{u['uf']}" for u in ficha["unidades"]]


def atributo(valor):
    return escape(json.dumps(valor, ensure_ascii=False), quote=True)


def cartao(slug, f):
    setores = f["setores"]
    tags = "".join(f"<li>{escape(tag)}</li>" for tag in f["tecnologias"])
    links = " · ".join(f'<a href="{escape(url)}">Fonte {i}</a>' for i, url in enumerate(f["fontes"], 1))
    data = date.fromisoformat(f["revisado_em"]).strftime("%d/%m/%Y")
    return f"""<article id="{slug}" data-ufs="{atributo([u['uf'] for u in f['unidades']])}" data-setores="{atributo(setores)}" data-tipo="{escape(f['atuacao'])}">
  <p class="local">{escape(" · ".join(locais(f)))}</p>
  <h3>{escape(f['nome'])}</h3>
  <p class="tipo">{escape(f['atuacao'])}</p>
  <p>{escape(f['resumo'])}</p>
  <p class="setor">{escape(" · ".join(setores))}</p>
  <ul class="tags">{tags}</ul>
  <footer>{links}<span>Revisão em {data}</span></footer>
</article>"""


def gerar():
    registros = carregar()
    linhas = ["<table>", "<tr><th>Empresa</th><th>Unidade</th><th>Atuação</th><th>O que desenvolve</th></tr>"]
    for slug, f in registros:
        linhas.append(f'<tr><td><a href="empresas/{slug}.json">{escape(f["nome"])}</a></td>'
                      f'<td>{escape(", ".join(locais(f)))}</td><td>{escape(f["atuacao"])}</td>'
                      f'<td>{escape(f["resumo"])}</td></tr>')
    linhas.append("</table>")
    readme = ROOT / "README.md"
    inicio, fim = "<!-- catalogo:inicio -->", "<!-- catalogo:fim -->"
    atual = readme.read_text(encoding="utf-8")
    conferir(atual.count(inicio) == atual.count(fim) == 1 and atual.index(inicio) < atual.index(fim),
             "revise os marcadores no README")
    novo = atual.split(inicio)[0] + inicio + "\n\n" + "\n".join(linhas) + "\n\n" + fim + atual.split(fim)[1]
    modelo = (ROOT / "site/modelo.html").read_text(encoding="utf-8")
    conferir(modelo.count("<!-- fichas -->") == 1, "revise o marcador do HTML")
    html = modelo.replace("<!-- fichas -->", "\n".join(cartao(s, f) for s, f in registros))
    return {readme: novo, ROOT / "docs/index.html": html}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verifica se os arquivos gerados estão atualizados")
    args = parser.parse_args()
    for path, conteudo in gerar().items():
        if args.check:
            conferir(path.is_file() and path.read_text(encoding="utf-8") == conteudo,
                     f"{path.name} desatualizado. Execute python3 scripts/gerar.py")
        else:
            path.write_text(conteudo, encoding="utf-8")
    print("Catálogo validado.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
