#!/usr/bin/env python3
"""Editor local da base empresas.json. Execute na pasta do projeto."""
import copy
import hashlib
import json
import os
import tempfile
import tkinter as tk
import unicodedata
from datetime import date
from pathlib import Path
from tkinter import messagebox, ttk

import gerar


ARQUIVO = Path(__file__).resolve().parent.parent / "empresas.json"


def assinatura(conteudo):
    return hashlib.sha256(conteudo).digest()


def criar_slug(nome):
    import re
    texto = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", texto).strip("-")


class Editor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Editor de empresas | Embarcados BR")
        self.geometry("1120x760")
        self.minsize(800, 540)
        dados = ARQUIVO.read_bytes()
        self.assinatura = assinatura(dados)
        self.empresas = json.loads(dados)
        if not isinstance(self.empresas, list):
            raise ValueError("O arquivo empresas.json deve conter uma lista.")
        self.original = copy.deepcopy(self.empresas)
        self.selecionada = None
        self.atualizando = False
        self.form_alterado = False
        self.campos = {}
        self.construir()
        self.atualizar_lista()
        self.protocol("WM_DELETE_WINDOW", self.fechar)

    def construir(self):
        principal = ttk.Panedwindow(self, orient="horizontal")
        principal.pack(fill="both", expand=True, padx=12, pady=12)
        lateral = ttk.Frame(principal, padding=(0, 0, 10, 0))
        painel = ttk.Frame(principal)
        principal.add(lateral, weight=1)
        principal.add(painel, weight=3)
        ttk.Label(lateral, text="Empresas", font=("", 15, "bold")).pack(anchor="w")
        self.busca = tk.StringVar()
        self.busca.trace_add("write", lambda *_: self.atualizar_lista())
        ttk.Entry(lateral, textvariable=self.busca).pack(fill="x", pady=8)
        quadro_lista = ttk.Frame(lateral)
        quadro_lista.pack(fill="both", expand=True)
        self.lista = tk.Listbox(quadro_lista, exportselection=False)
        barra = ttk.Scrollbar(quadro_lista, command=self.lista.yview)
        self.lista.configure(yscrollcommand=barra.set)
        self.lista.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        self.lista.bind("<<ListboxSelect>>", self.selecionar)
        ttk.Button(lateral, text="Adicionar empresa", command=self.adicionar).pack(fill="x", pady=(8, 3))
        ttk.Button(lateral, text="Excluir selecionada", command=self.excluir).pack(fill="x")
        topo = ttk.Frame(painel)
        topo.pack(fill="x")
        self.titulo = ttk.Label(topo, text="Selecione uma empresa", font=("", 15, "bold"))
        self.titulo.pack(side="left")
        self.estado = ttk.Label(painel, text="", foreground="#4b655d")
        self.estado.pack(anchor="w", pady=(5, 8))
        canvas = tk.Canvas(painel, highlightthickness=0)
        scrollbar = ttk.Scrollbar(painel, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        formulario = ttk.Frame(canvas)
        janela = canvas.create_window((0, 0), window=formulario, anchor="nw")
        formulario.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(janela, width=e.width))
        for chave, titulo, altura in [
            ("nome", "Nome", 1), ("slug", "Slug (identificador do link)", 1),
            ("unidades", "Unidades — uma por linha, no formato Cidade / UF", 3),
            ("atuacao", "Atuação", 0), ("resumo", "Resumo", 3),
            ("setores", "Setores — um por linha", 3),
            ("tecnologias", "Tecnologias — uma por linha", 3),
            ("fontes", "Fontes — uma URL por linha", 3),
            ("revisado_em", "Data de conferência — AAAA-MM-DD", 1),
            ("pendencias", "Pendências — uma por linha", 4),
        ]:
            ttk.Label(formulario, text=titulo).pack(anchor="w", pady=(7, 2))
            if altura == 0:
                widget = ttk.Combobox(formulario, state="readonly", values=("A verificar", "Produto próprio", "Projetos para terceiros", "Ambos"))
                widget.bind("<<ComboboxSelected>>", self.marcar_form)
            else:
                widget = tk.Text(formulario, height=altura, wrap="word", undo=True)
                widget.bind("<<Modified>>", self.modificado)
            widget.pack(fill="x")
            self.campos[chave] = widget
        botoes = ttk.Frame(formulario)
        botoes.pack(fill="x", pady=14)
        ttk.Button(botoes, text="Aplicar alterações da ficha", command=self.aplicar).pack(side="left")
        ttk.Button(botoes, text="Salvar arquivo JSON", command=self.salvar).pack(side="right")
        self.habilitar(False)

    def habilitar(self, ativar):
        for chave, widget in self.campos.items():
            widget.configure(state=("readonly" if chave == "atuacao" else "normal") if ativar else "disabled")

    def marcar_form(self, _evento=None):
        if not self.atualizando:
            self.form_alterado = True
            self.estado.configure(text="Ficha com alterações ainda não aplicadas.")

    def modificado(self, evento):
        widget = evento.widget
        if widget.edit_modified():
            self.marcar_form()
            widget.edit_modified(False)

    def atualizar_lista(self):
        termo = self.busca.get().casefold()
        self.indices = [i for i, item in enumerate(self.empresas) if termo in item.get("nome", "").casefold() or termo in item.get("slug", "").casefold() or termo == str(i + 1)]
        self.lista.delete(0, "end")
        for i in self.indices:
            self.lista.insert("end", f"{i + 1:03d}  {self.empresas[i].get('nome', '')}")
        if self.selecionada in self.indices:
            indice = self.indices.index(self.selecionada)
            self.lista.selection_set(indice)
            self.lista.see(indice)

    def trocar(self):
        if not self.form_alterado:
            return True
        resposta = messagebox.askyesnocancel("Ficha alterada", "Aplicar as alterações desta ficha antes de continuar?", parent=self)
        if resposta is None:
            return False
        return self.aplicar() if resposta else True

    def selecionar(self, _evento=None):
        selecao = self.lista.curselection()
        if not selecao:
            return
        indice = self.indices[selecao[0]]
        if indice == self.selecionada:
            return
        if not self.trocar():
            self.atualizar_lista()
            return
        self.mostrar(indice)

    def mostrar(self, indice):
        self.selecionada = indice
        item = self.empresas[indice]
        self.habilitar(True)
        self.atualizando = True
        self.titulo.configure(text=f"Empresa {indice + 1}  ·  {item['nome']}")
        for chave, widget in self.campos.items():
            valor = item.get(chave)
            if chave == "unidades":
                valor = "\n".join(f"{u['cidade']} / {u['uf']}" for u in valor)
            elif isinstance(valor, list):
                valor = "\n".join(valor)
            elif valor is None:
                valor = ""
            if chave == "atuacao":
                widget.set(valor or "A verificar")
            else:
                widget.delete("1.0", "end")
                widget.insert("1.0", valor)
                widget.edit_modified(False)
        self.atualizando = False
        self.form_alterado = False
        self.estado.configure(text="Edite os campos e salve o arquivo para gravar as mudanças.")
        self.atualizar_lista()

    def obter_ficha(self):
        item = copy.deepcopy(self.empresas[self.selecionada])
        for chave, widget in self.campos.items():
            valor = widget.get() if chave == "atuacao" else widget.get("1.0", "end-1c").strip()
            if chave == "unidades":
                unidades = []
                for linha in valor.splitlines():
                    if not linha.strip():
                        continue
                    partes = linha.rsplit("/", 1)
                    if len(partes) != 2:
                        raise ValueError("Cada unidade deve usar o formato Cidade / UF.")
                    unidades.append({"cidade": partes[0].strip(), "uf": partes[1].strip().upper()})
                item[chave] = unidades
            elif chave in ("setores", "tecnologias", "fontes", "pendencias"):
                item[chave] = [linha.strip() for linha in valor.splitlines() if linha.strip()]
            elif chave == "atuacao":
                item[chave] = None if valor == "A verificar" else valor
            elif chave == "resumo":
                item[chave] = valor or None
            else:
                item[chave] = valor
        item["id"] = self.selecionada + 1
        if not item["slug"]:
            item["slug"] = criar_slug(item["nome"])
        if item["atuacao"] is None and "atuação" not in item["pendencias"]:
            item["pendencias"].append("atuação")
        if item["resumo"] is None and "resumo" not in item["pendencias"]:
            item["pendencias"].append("resumo")
        if not item["pendencias"]:
            item.pop("pendencias", None)
        gerar.validar(item)
        for i, outro in enumerate(self.empresas):
            if i != self.selecionada and outro["slug"] == item["slug"]:
                raise ValueError("Este slug já está em uso.")
            if i != self.selecionada and gerar.normalizar(outro["nome"]) == gerar.normalizar(item["nome"]):
                raise ValueError("Já existe uma empresa com este nome.")
        return item

    def aplicar(self):
        if self.selecionada is None:
            return True
        try:
            item = self.obter_ficha()
        except (ValueError, TypeError) as erro:
            messagebox.showerror("Confira a ficha", str(erro), parent=self)
            return False
        self.empresas[self.selecionada] = item
        self.mostrar(self.selecionada)
        return True

    def adicionar(self):
        if not self.trocar():
            return
        self.empresas.append({"id": len(self.empresas) + 1, "slug": "", "nome": "Nova empresa", "unidades": [], "atuacao": None, "setores": [], "resumo": None, "tecnologias": [], "fontes": [], "revisado_em": date.today().isoformat(), "pendencias": []})
        self.busca.set("")
        self.mostrar(len(self.empresas) - 1)
        self.campos["nome"].focus_set()

    def excluir(self):
        if self.selecionada is None:
            return
        nome = self.empresas[self.selecionada]["nome"]
        if not messagebox.askyesno("Excluir empresa", f"Excluir {nome} da lista? A alteração será gravada ao salvar.", parent=self):
            return
        self.empresas.pop(self.selecionada)
        self.selecionada = None
        self.form_alterado = False
        self.habilitar(False)
        self.titulo.configure(text="Selecione uma empresa")
        self.estado.configure(text="Exclusão pendente. Salve para gravar.")
        self.atualizar_lista()

    def salvar(self):
        if not self.aplicar():
            return
        atualizadas = copy.deepcopy(self.empresas)
        try:
            ids, slugs, nomes = set(), set(), set()
            for i, item in enumerate(atualizadas, 1):
                item["id"] = i
                gerar.validar(item)
                nome = gerar.normalizar(item["nome"])
                if item["slug"] in slugs or nome in nomes:
                    raise ValueError(f"Cadastro duplicado: {item['nome']}")
                slugs.add(item["slug"])
                nomes.add(nome)
            conteudo = (json.dumps(atualizadas, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
            if assinatura(ARQUIVO.read_bytes()) != self.assinatura:
                raise ValueError("O arquivo mudou desde que foi aberto. Reabra o editor para carregar a versão atual.")
            fd, caminho = tempfile.mkstemp(prefix=".empresas-", suffix=".tmp", dir=ARQUIVO.parent)
            try:
                with os.fdopen(fd, "wb") as arquivo:
                    arquivo.write(conteudo)
                    arquivo.flush()
                    os.fsync(arquivo.fileno())
                os.chmod(caminho, ARQUIVO.stat().st_mode & 0o777)
                os.replace(caminho, ARQUIVO)
            finally:
                if os.path.exists(caminho):
                    os.unlink(caminho)
        except (OSError, ValueError, TypeError) as erro:
            messagebox.showerror("Não foi possível salvar", str(erro), parent=self)
            return
        self.empresas = atualizadas
        self.original = copy.deepcopy(atualizadas)
        self.assinatura = assinatura(conteudo)
        self.atualizar_lista()
        if self.selecionada is not None:
            self.mostrar(self.selecionada)
        messagebox.showinfo("Arquivo salvo", f"{len(atualizadas)} empresas salvas com IDs sequenciais. Execute o gerador para atualizar o site e o catálogo.", parent=self)

    def fechar(self):
        if (self.form_alterado or self.empresas != self.original) and not messagebox.askyesno("Alterações pendentes", "Fechar sem salvar as alterações no arquivo?", parent=self):
            return
        self.destroy()


if __name__ == "__main__":
    try:
        Editor().mainloop()
    except (OSError, ValueError, json.JSONDecodeError) as erro:
        print(f"Não foi possível abrir o editor: {erro}")
