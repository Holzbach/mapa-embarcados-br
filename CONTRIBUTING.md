# Como contribuir

## Indicar ou corrigir pelo navegador

Abra **Issues → New issue** e escolha **Indicar empresa** ou **Corrigir cadastro**. Qualquer pessoa com conta no GitHub pode sugerir uma alteração. Para corrigir, informe o nome do cadastro, a mudança e a referência que a justifica. Use o mesmo formulário se a empresa encerrou atividades, mudou de cidade ou se duas fichas descrevem a mesma equipe.

Um mantenedor confere as fontes, prepara ou revisa a alteração e vincula a issue ao pull request. A publicação acontece após a revisão e a integração na branch publicada.

## Que empresas entram?

Inclua empresas com desenvolvimento de hardware, firmware ou software embarcado no Brasil. Valem fabricantes com engenharia própria, consultorias e casas de projetos. Uma unidade brasileira de multinacional também pode entrar. Revenda, representação, instalação, montagem de placas ou distribuição, por si sós, são insuficientes para demonstrar desenvolvimento.

Informe a cidade da equipe técnica. Um endereço comercial isolado é insuficiente. Em empresas com uma única unidade divulgada, consulte o endereço junto com a descrição da atividade de engenharia. Quando a empresa tiver várias unidades, associe apenas as localidades para as quais houver evidência. Se persistir dúvida, registre-a na issue para revisão.

Prefira documentação de produto, página de engenharia, estudo de caso, catálogo institucional ou vaga publicada pela própria organização. Descreva a atividade em suas palavras e cite URLs diretas. Cadastre tecnologias apenas quando a fonte as associar à empresa. Deixe setores ou tecnologias em branco quando faltarem informações.

## Revisar cadastros importados

As fichas provenientes do Guia de Sistemas Embarcados conservam o município e a UF informados pela comunidade. Cada ocorrência tem em `fontes` um link permanente para a linha de origem. Links institucionais herdados também devem ser conferidos. A data marca a consulta às referências disponíveis. A lista `pendencias` indica o trabalho de verificação restante.

Para resolver uma pendência, consulte uma fonte que documente a atividade local, atualize o campo correspondente, acrescente a referência e remova a pendência resolvida. Use a data da nova consulta em `revisado_em`. Quando a lista estiver vazia, o aviso desaparece.

## Alterar as fichas por pull request

1. Abra [empresas.json](empresas.json). Procure pelo nome da empresa ou por seu identificador.
2. Para incluir uma empresa, acrescente um objeto à lista, seguindo uma ficha existente. Para uma correção ou mudança de nome, edite o objeto e conserve seu `id`. O gerador ordena as páginas em memória, então você pode acrescentar a ficha no final do JSON.
3. Preencha os campos abaixo. Uma ficha pode abranger mais de uma unidade. Crie linhas separadas em `unidades` para cada par de cidade e UF.
4. Na raiz, execute `python3 scripts/gerar.py` e depois `python3 scripts/gerar.py --check`. Abra `docs/index.html` e procure pela empresa.
5. Inclua `empresas.json` e os arquivos atualizados pelo gerador (README, CATALOGO.md e HTML) no pull request. Se houver uma issue associada, mencione-a na descrição com `Closes #123`, substituindo 123 pelo número correspondente.

| Campo | Como preencher |
|---|---|
| `id` | Identificador estável e único, em letras minúsculas sem acento, dígitos e hífens (exemplo: `ie-tecnologia`). |
| `nome` | Nome público da empresa. |
| `unidades` | Lista de objetos com `cidade` e `uf`. Use a sigla oficial da UF. |
| `atuacao` | Use exatamente `Produto próprio`, `Projetos para terceiros` ou `Ambos`. Se a atuação for desconhecida, use `null` e registre `atuação` nas pendências. |
| `resumo` | Uma frase sobre o que a equipe desenvolve, de preferência com um produto ou aplicação. Se desconhecido, use `null` e registre `resumo` nas pendências. |
| `setores` | Lista de mercados atendidos. Reutilize termos existentes, como `Transportes`, `Indústria` e `Energia`. Use `[]` se desconhecidos. |
| `tecnologias` | Lista de tecnologias ou competências documentadas, como `Firmware`, `CAN` ou `Linux embarcado`. Use `[]` se desconhecidas. |
| `fontes` | Uma ou mais URLs públicas que, em conjunto, sustentem a ficha. O catálogo por estado usa a primeira como link da empresa. |
| `pendencias` | Lista opcional de campos ou observações para revisão manual. |
| `revisado_em` | Dia em que as referências foram conferidas, no formato YYYY-MM-DD. |

## Manter o site

A estrutura visual está em `site/modelo.html`. O CSS e a lógica de busca ficam em `docs/estilo.css` e `docs/catalogo.js`. Execute o gerador após editar o modelo HTML. Os nomes das tecnologias e dos setores são pesquisáveis sem acentos. O filtro de atuação inclui empresas com `Ambos` nas buscas por produto próprio e projetos para terceiros.
