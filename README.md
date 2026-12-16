# Mapa de Sistemas Embarcados do Brasil

Conheça as equipes que desenvolvem hardware, firmware e software embarcado no Brasil. Escolha um estado para ver em quais cidades elas estão, o que desenvolvem e quais aceitam projetos para terceiros.

**[Explorar o catálogo por estado →](CATALOGO.md)**

<!-- catalogo:inicio -->

[Amazonas (10)](CATALOGO.md#uf-am) · [Ceará (2)](CATALOGO.md#uf-ce) · [Distrito Federal (1)](CATALOGO.md#uf-df) · [Espírito Santo (2)](CATALOGO.md#uf-es) · [Minas Gerais (49)](CATALOGO.md#uf-mg) · [Paraná (10)](CATALOGO.md#uf-pr) · [Pernambuco (3)](CATALOGO.md#uf-pe) · [Rio de Janeiro (3)](CATALOGO.md#uf-rj) · [Rio Grande do Norte (1)](CATALOGO.md#uf-rn) · [Rio Grande do Sul (6)](CATALOGO.md#uf-rs) · [Santa Catarina (10)](CATALOGO.md#uf-sc) · [São Paulo (136)](CATALOGO.md#uf-sp)

<!-- catalogo:fim -->

A data de conferência indica quando a fonte foi consultada. As fichas importadas do Guia de Sistemas Embarcados mostram quais informações precisam de verificação manual.

## Como contribuir

Conhece uma empresa da sua região? Use **Issues → New issue → Indicar empresa**. Para atualizar uma ficha, escolha **Corrigir cadastro**. [Guia de contribuição](CONTRIBUTING.md)

<details>
<summary>Usar o catálogo localmente e publicar no GitHub Pages</summary>

## Usar o catálogo localmente

Abra `docs/index.html` no navegador, inclusive sem conexão. Experimente buscar `CAN` ou combinar `SC`, `Projetos para terceiros` e `Linux`.

Todos os cadastros ficam em [empresas.json](empresas.json). Depois de editar a base, gere e confira as páginas antes do commit. Na raiz do repositório, use Python 3.9 ou superior.

```sh
python3 scripts/gerar.py
python3 scripts/gerar.py --check
```

O primeiro comando atualiza o índice acima, o catálogo por estado e a página em `docs/`. O segundo verifica se as fichas são válidas e se os arquivos gerados estão em dia. Inclua os arquivos gerados no mesmo commit. O GitHub Actions repete a verificação em cada push e pull request.

## Publicar no GitHub Pages

1. Faça o primeiro commit com todo o conteúdo do pacote, inclusive a pasta oculta `.github/`.
2. No repositório, abra **Settings → Pages → Build and deployment**.
3. Em **Source**, selecione **Deploy from a branch**. Escolha a branch com os arquivos, a pasta **/docs** e clique em **Save**.
4. Quando o GitHub exibir o link do site, adicione-o ao campo **Website** em **About** no repositório.

No domínio padrão do Pages, os links de contribuição no site identificam o repositório pelo endereço publicado. Em cópias locais e domínios personalizados, exibem as instruções para contribuir pela aba Issues. [Documentação do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

</details>

## Referências da comunidade

- [Guia de Sistemas Embarcados — lista de empresas](https://github.com/guia-de-sistemas-embarcados/lista-de-empresas) reúne empresas e instituições por localidade.
- [Brazil Silicon Roadmap](https://github.com/MattGrossi12/brazil_silicon_roadmap) inspirou a organização por polos de desenvolvimento.
- [Agenda Tech Brasil](https://github.com/agenda-tech-brasil/agenda-tech-brasil) inspirou a contribuição pelo GitHub.
