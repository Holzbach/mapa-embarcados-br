# Como contribuir

## Indicar ou corrigir pelo navegador

Abra **Issues → New issue** e escolha **Indicar empresa** ou **Corrigir cadastro**. Qualquer pessoa com conta no GitHub pode sugerir uma alteração. Para corrigir, informe o nome do cadastro, a mudança e a referência que a justifica. Use o mesmo formulário se a empresa encerrou atividades, mudou de cidade ou se duas fichas descrevem a mesma equipe.

Um mantenedor confere as fontes, prepara ou revisa a alteração e vincula a issue ao pull request. A publicação acontece após a revisão e a integração na branch publicada.

## Que empresas entram?

Inclua empresas com desenvolvimento de hardware, firmware ou software embarcado no Brasil. Valem fabricantes com engenharia própria, consultorias e casas de projetos. Uma unidade brasileira de multinacional também pode entrar. Revenda, representação, instalação, montagem de placas ou distribuição, por si sós, são insuficientes para demonstrar desenvolvimento.

Informe a cidade da equipe técnica. Um endereço comercial isolado é insuficiente. Em empresas com uma única unidade divulgada, consulte o endereço junto com a descrição da atividade de engenharia. Quando a empresa tiver várias unidades, associe apenas as localidades para as quais houver evidência. Se persistir dúvida, registre-a na issue para revisão.

Prefira documentação de produto, página de engenharia, estudo de caso, catálogo institucional ou vaga publicada pela própria organização. Descreva a atividade em suas palavras e cite URLs diretas. Cadastre tecnologias apenas quando a fonte as associar à empresa. Deixe setores ou tecnologias em branco quando faltarem informações.

## Alterar as fichas por pull request

1. Procure o nome e as unidades da empresa em `empresas/` para evitar duplicatas.
2. Para uma inclusão, copie uma ficha semelhante. Use o nome da empresa em minúsculas, sem acentos, com hífens entre palavras, por exemplo `navitas.json`. Para correções, edite o arquivo existente.
3. Preencha os campos abaixo. Uma ficha pode abranger mais de uma unidade. Crie linhas separadas em `unidades` para cada par de cidade e UF.
4. Na raiz, execute `python3 scripts/gerar.py` e depois `python3 scripts/gerar.py --check`. Abra `docs/index.html` e procure pela empresa.
5. Inclua a ficha, o README e o HTML atualizados no pull request. Se houver uma issue associada, mencione-a na descrição com `Closes #123`, substituindo 123 pelo número correspondente.

| Campo | Como preencher |
|---|---|
| `nome` | Nome público da empresa. |
| `unidades` | Lista de objetos com `cidade` e `uf`. Use a sigla oficial da UF. |
| `atuacao` | Use exatamente `Produto próprio`, `Projetos para terceiros` ou `Ambos`. Registre apenas os modelos que as fontes documentam. |
| `resumo` | Uma frase sobre o que a equipe desenvolve, de preferência com um produto ou aplicação. |
| `setores` | Lista de mercados atendidos. Reutilize termos existentes, como `Transportes`, `Indústria` e `Energia`. Use `[]` se desconhecidos. |
| `tecnologias` | Lista de tecnologias ou competências documentadas, como `Firmware`, `CAN` ou `Linux embarcado`. Use `[]` se desconhecidas. |
| `fontes` | Uma ou mais URLs públicas que, em conjunto, sustentem a ficha. |
| `revisado_em` | Dia em que as referências foram conferidas, no formato YYYY-MM-DD. |

## Manter o site

A estrutura visual está em `site/modelo.html`. O CSS e a lógica de busca ficam em `docs/estilo.css` e `docs/catalogo.js`. Execute o gerador após editar o modelo HTML. Os nomes das tecnologias e dos setores são pesquisáveis sem acentos. O filtro de atuação inclui empresas com `Ambos` nas buscas por produto próprio e projetos para terceiros.
