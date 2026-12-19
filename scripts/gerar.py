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
UFS = {
    "AC": "Acre", "AL": "Alagoas", "AM": "Amazonas", "AP": "Amapá",
    "BA": "Bahia", "CE": "Ceará", "DF": "Distrito Federal", "ES": "Espírito Santo",
    "GO": "Goiás", "MA": "Maranhão", "MG": "Minas Gerais", "MS": "Mato Grosso do Sul",
    "MT": "Mato Grosso", "PA": "Pará", "PB": "Paraíba", "PE": "Pernambuco",
    "PI": "Piauí", "PR": "Paraná", "RJ": "Rio de Janeiro", "RN": "Rio Grande do Norte",
    "RO": "Rondônia", "RR": "Roraima", "RS": "Rio Grande do Sul", "SC": "Santa Catarina",
    "SE": "Sergipe", "SP": "São Paulo", "TO": "Tocantins",
}
TIPOS = {"Produto próprio", "Projetos para terceiros", "Ambos"}
CAMPOS = {"id", "slug", "nome", "unidades", "atuacao", "setores", "resumo", "tecnologias", "fontes", "revisado_em"}


def normalizar(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto.casefold())
                   if not unicodedata.combining(c))


def conferir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def texto(valor):
    return isinstance(valor, str) and bool(valor.strip()) and valor == valor.strip() and len(valor.splitlines()) == 1


def validar(ficha):
    conferir(isinstance(ficha, dict) and set(ficha) - {"pendencias"} == CAMPOS, "campos ausentes ou desconhecidos")
    conferir(type(ficha["id"]) is int and ficha["id"] > 0, "id deve ser um inteiro positivo")
    conferir(texto(ficha["slug"]) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ficha["slug"]),
             "slug inválido (exemplo: ie-tecnologia)")
    pendencias = ficha.get("pendencias", [])
    conferir(isinstance(pendencias, list) and all(map(texto, pendencias)), "revise as pendências")
    for campo in ("nome", "revisado_em"):
        conferir(texto(ficha[campo]), f"revise {campo}")
    if ficha["atuacao"] is None:
        conferir("atuação" in pendencias, "sinalize a atuação pendente")
    else:
        conferir(texto(ficha["atuacao"]) and ficha["atuacao"] in TIPOS, "tipo de atuação inválido")
    if ficha["resumo"] is None:
        conferir("resumo" in pendencias, "sinalize o resumo pendente")
    else:
        conferir(texto(ficha["resumo"]), "revise resumo")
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
    arquivo = ROOT / "empresas.json"
    conferir(not any((ROOT / "empresas").glob("*.json")),
             "há fichas no diretório antigo empresas/. Migre os registros para empresas.json")
    fichas = json.loads(arquivo.read_text(encoding="utf-8"))
    conferir(isinstance(fichas, list), "empresas.json deve conter uma lista de empresas")
    ids, slugs, nomes = set(), set(), set()
    for posicao, ficha in enumerate(fichas, 1):
        try:
            # No formato anterior, o id textual também identificava o cartão no HTML.
            if isinstance(ficha, dict) and "slug" not in ficha and isinstance(ficha.get("id"), str):
                ficha["slug"] = ficha["id"]
                ficha["id"] = posicao
            validar(ficha)
            nome = normalizar(ficha["nome"])
            conferir(ficha["id"] not in ids, f"id repetido: {ficha['id']}")
            conferir(ficha["slug"] not in slugs, f"slug repetido: {ficha['slug']}")
            conferir(nome not in nomes, f"empresa repetida: {ficha['nome']}")
            ids.add(ficha["id"])
            slugs.add(ficha["slug"])
            nomes.add(nome)
        except ValueError as erro:
            raise ValueError(f"empresas.json, empresa {posicao} — {erro}") from erro
    return sorted(fichas, key=lambda ficha: normalizar(ficha["nome"]))


def locais(ficha):
    return [f"{u['cidade']}/{u['uf']}" for u in ficha["unidades"]]


def atributo(valor):
    return escape(json.dumps(valor, ensure_ascii=False), quote=True)


def aviso_revisao(ficha):
    pendencias = ficha.get("pendencias", [])
    return "Verificar manualmente: " + "; ".join(pendencias) + "." if pendencias else ""


def cartao(f):
    setores = f["setores"]
    tipo = escape(f["atuacao"] or "A verificar")
    aviso = aviso_revisao(f)
    nota = f'<p class="pendencia">{escape(aviso)}</p>\n  ' if aviso else ""
    tags = "".join(f"<li>{escape(tag)}</li>" for tag in f["tecnologias"])
    links = " · ".join(f'<a href="{escape(url)}">Fonte {i}</a>' for i, url in enumerate(f["fontes"], 1))
    data = date.fromisoformat(f["revisado_em"]).strftime("%d/%m/%Y")
    return f"""<article id="{f['slug']}" data-ufs="{atributo([u['uf'] for u in f['unidades']])}" data-setores="{atributo(setores)}" data-tipo="{tipo}">
  <p class="local">{escape(" · ".join(locais(f)))}</p>
  <h3>{escape(f['nome'])}</h3>
  <p class="tipo">{tipo}</p>
  <p>{escape(f['resumo'] or "")}</p>
  <p class="setor">{escape(" · ".join(setores))}</p>
  <ul class="tags">{tags}</ul>
  {nota}<footer>{links}<span>Fontes conferidas em {data}</span></footer>
</article>"""


def catalogo_por_estado(registros):
    por_uf = {}
    for ficha in registros:
        cidades = {}
        for unidade in ficha["unidades"]:
            cidades.setdefault(unidade["uf"], []).append(unidade["cidade"])
        for uf, nomes in cidades.items():
            por_uf.setdefault(uf, []).append((ficha, sorted(nomes, key=normalizar)))

    estados = sorted(por_uf, key=lambda uf: normalizar(UFS[uf]))

    def indice(arquivo):
        return " · ".join(
            f"[{UFS[uf]} ({len(por_uf[uf])})]({arquivo}#uf-{uf.lower()})"
            for uf in estados
        ) or "Aguardando a primeira ficha."

    linhas = ["# Empresas por estado", "", "Escolha uma UF para consultar as organizações listadas. O nome abre a primeira referência disponível. Nas fichas importadas, confira as pendências antes de usar a localização ou a atividade como referência técnica.", "",
              indice(""), ""]
    for uf in estados:
        linhas.extend([f'<a name="uf-{uf.lower()}"></a>', "", f"## {UFS[uf]} ({uf})", "",
                       "<table>", "<tr><th>Empresa</th><th>Cidade</th><th>Atuação</th><th>O que desenvolve</th></tr>"])
        for ficha, cidades in por_uf[uf]:
            fonte = escape(ficha["fontes"][0])
            aviso = escape(aviso_revisao(ficha))
            descricao = escape(ficha["resumo"] or "")
            if aviso:
                descricao += ("<br>" if descricao else "") + f"<em>{aviso}</em>"
            linhas.append(f'<tr><td><a href="{fonte}">{escape(ficha["nome"])}</a></td>'
                          f'<td>{escape(", ".join(cidades))}</td><td>{escape(ficha["atuacao"] or "A verificar")}</td>'
                          f'<td>{descricao}</td></tr>')
        linhas.extend(["</table>", "", "[↑ Escolher outro estado](#empresas-por-estado)", ""])
    return indice("CATALOGO.md"), "\n".join(linhas)


def gerar():
    registros = carregar()
    indice, catalogo = catalogo_por_estado(registros)
    readme = ROOT / "README.md"
    inicio, fim = "<!-- catalogo:inicio -->", "<!-- catalogo:fim -->"
    atual = readme.read_text(encoding="utf-8")
    conferir(atual.count(inicio) == atual.count(fim) == 1 and atual.index(inicio) < atual.index(fim),
             "revise os marcadores no README")
    novo = atual.split(inicio)[0] + inicio + "\n\n" + indice + "\n\n" + fim + atual.split(fim)[1]
    modelo = (ROOT / "site/modelo.html").read_text(encoding="utf-8")
    conferir(modelo.count("<!-- fichas -->") == 1, "revise o marcador do HTML")
    html = modelo.replace("<!-- fichas -->", "\n".join(cartao(ficha) for ficha in registros))
    return {readme: novo, ROOT / "CATALOGO.md": catalogo, ROOT / "docs/index.html": html}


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
