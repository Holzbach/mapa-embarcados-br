# Mapa de Sistemas Embarcados do Brasil

Diretório colaborativo das equipes que desenvolvem hardware, firmware ou software embarcado no Brasil. Consulte onde a equipe atua, o que ela desenvolve e se trabalha com produtos próprios ou projetos para terceiros. Cada ficha inclui as fontes públicas consultadas.

**Indique uma empresa ou corrija um cadastro** pela aba **Issues → New issue**. Os dois formulários podem ser preenchidos pelo navegador. Também aceitamos alterações por pull request. [Guia de contribuição](CONTRIBUTING.md)

## Empresas

A tabela é gerada a partir das fichas em [empresas/](empresas/). Clique no nome para consultar tecnologias, setores, fontes e data da revisão. Na versão web, os filtros de estado, setor e atuação podem ser combinados com a busca por nome, cidade ou tecnologia.

<!-- catalogo:inicio -->

<table>
<tr><th>Empresa</th><th>Unidade</th><th>Atuação</th><th>O que desenvolve</th></tr>
<tr><td><a href="empresas/aeroriver.json">Aeroriver</a></td><td>Manaus/AM</td><td>Produto próprio</td><td>Integra hardware, sensores, atuadores e firmware a um veículo de efeito solo desenvolvido para a região amazônica.</td></tr>
<tr><td><a href="empresas/arctronic.json">ArcTronic</a></td><td>Porto Alegre/RS</td><td>Projetos para terceiros</td><td>Desenvolve eletrônica microcontrolada, firmware, protótipos e jigas de teste conforme a especificação do cliente.</td></tr>
<tr><td><a href="empresas/confluenti.json">Confluenti</a></td><td>Fortaleza/CE</td><td>Projetos para terceiros</td><td>Atua em projetos de eletrônica e firmware, com experiência em equipamentos para fiscalização de trânsito e medição de velocidade.</td></tr>
<tr><td><a href="empresas/developnow.json">DevelopNow</a></td><td>São Carlos/SP</td><td>Projetos para terceiros</td><td>Desenvolve hardware e firmware sob encomenda, incluindo equipamentos de laboratório para pesquisa em eletrônica impressa.</td></tr>
<tr><td><a href="empresas/eck.json">ECK Engenharia Eletrônica</a></td><td>São Paulo/SP</td><td>Projetos para terceiros</td><td>Desenvolve placas e firmware sob demanda para equipamentos de medição e produtos conectados.</td></tr>
<tr><td><a href="empresas/engflex.json">Engflex</a></td><td>Cachoeirinha/RS</td><td>Projetos para terceiros</td><td>Oferece desenvolvimento de hardware e firmware para projetos de clientes.</td></tr>
<tr><td><a href="empresas/espectro.json">ESPECTRO</a></td><td>Campinas/SP</td><td>Projetos para terceiros</td><td>Projeta placas e desenvolve firmware para microcontroladores e lógica programável em aplicações de automação e telecomunicações.</td></tr>
<tr><td><a href="empresas/frt.json">FRT Tecnologia</a></td><td>Jaboatão dos Guararapes/PE</td><td>Produto próprio</td><td>Desenvolve painéis eletrônicos e equipamentos de controle e segurança operacional para veículos.</td></tr>
<tr><td><a href="empresas/gutierre.json">Gutierre Tecnologia</a></td><td>Curitiba/PR</td><td>Projetos para terceiros</td><td>Desenvolve firmware e configura sistemas Linux para o hardware de produtos de clientes.</td></tr>
<tr><td><a href="empresas/ie-tecnologia.json">IE Tecnologia</a></td><td>Itajubá/MG</td><td>Produto próprio</td><td>Desenvolve medidores conectados para energia, água e temperatura, incluindo o firmware dos equipamentos.</td></tr>
<tr><td><a href="empresas/iotdata.json">IoTData</a></td><td>Belo Horizonte/MG</td><td>Produto próprio</td><td>Projeta a eletrônica e o firmware de equipamentos de telemetria para monitoramento em campo.</td></tr>
<tr><td><a href="empresas/navitas.json">Navitas Tecnologia</a></td><td>Joinville/SC</td><td>Projetos para terceiros</td><td>Projeta esquemáticos e placas e desenvolve o firmware até a entrega do protótipo funcional.</td></tr>
<tr><td><a href="empresas/novus.json">NOVUS</a></td><td>Canoas/RS</td><td>Produto próprio</td><td>Desenvolve controladores de processo e temperatura, registradores de dados e transmissores industriais.</td></tr>
<tr><td><a href="empresas/oiton1.json">OitoN1</a></td><td>Florianópolis/SC</td><td>Projetos para terceiros</td><td>Desenvolve eletrônica e firmware sob encomenda, da prototipagem à produção.</td></tr>
<tr><td><a href="empresas/pleiades.json">Pleiades</a></td><td>Campinas/SP</td><td>Projetos para terceiros</td><td>Projeta placas e desenvolve BSPs, drivers e firmware para equipamentos conectados.</td></tr>
</table>

<!-- catalogo:fim -->

## Usar o catálogo localmente

Abra `docs/index.html` no navegador, inclusive sem conexão. Experimente buscar `CAN` ou combinar `SC`, `Projetos para terceiros` e `Linux`.

Após adicionar ou editar uma ficha, execute na raiz do repositório, com Python 3.9 ou superior:

```sh
python3 scripts/gerar.py
python3 scripts/gerar.py --check
```

O primeiro comando atualiza a tabela acima e a página em `docs/`. O segundo verifica se as fichas são válidas e se as duas saídas estão em dia. Inclua os arquivos gerados no mesmo commit. O GitHub Actions repete a verificação em cada push e pull request.

## Publicar no GitHub Pages

1. Faça o primeiro commit com todo o conteúdo do pacote, inclusive a pasta oculta `.github/`.
2. No repositório, abra **Settings → Pages → Build and deployment**.
3. Em **Source**, selecione **Deploy from a branch**. Escolha a branch com os arquivos, a pasta **/docs** e clique em **Save**.
4. Quando o GitHub exibir o link do site, adicione-o ao campo **Website** em **About** no repositório.

No domínio padrão do Pages, os links de contribuição no site identificam o repositório pelo endereço publicado. Em cópias locais e domínios personalizados, exibem as instruções para contribuir pela aba Issues. [Documentação do GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Referências da comunidade

- [Guia de Sistemas Embarcados — lista de empresas](https://github.com/guia-de-sistemas-embarcados/lista-de-empresas) reúne empresas e instituições por localidade.
- [Brazil Silicon Roadmap](https://github.com/MattGrossi12/brazil_silicon_roadmap) inspirou a organização por polos de desenvolvimento.
- [Agenda Tech Brasil](https://github.com/agenda-tech-brasil/agenda-tech-brasil) inspirou a contribuição pelo GitHub.
