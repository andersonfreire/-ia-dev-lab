## Comparação de Prompts: Limpeza de Dados
**Prompt fraco:** "Crie um script de limpeza de dados em Python."

**Prompt eficaz:** "Crie a função `limpar_dados_cadastrais(df)` em Python dentro de um novo arquivo em `src/data/preprocess.py`, utilizando a biblioteca Pandas. A função deve remover linhas com valores ausentes e converter todas as strings da coluna 'email' para minúsculas. Siga rigorosamente o padrão `snake_case` e inclua type hints, conforme o nosso `AGENTS.md`. Não utilize laços de repetição (`for`/`while`); aplique exclusivamente operações vetorizadas do Pandas. Ao final, descreva como eu posso rodar um teste básico para validar a função."

**Resultado:**
O prompt genérico resultou em geração de código excessiva, onde a IA ignorou ferramentas otimizadas e modificou a estrutura do repositório sem permissão. Em contraste, o prompt eficaz gerou uma solução concisa e de melhor desempenho, utilizando as operações solicitadas da biblioteca Pandas no diretório especificado. A qualidade do código do resultado do prompt eficaz foi superior por aderir às convenções de type hints e a nomenclatura exigidas no contexto do projeto. Além disso, os limites estabelecidos garantiram que o agente propusesse a validação de forma a ser consultada, evitando a execução de testes sem a devida solicitação e a instalação não autorizada de dependências.

**Modelo Utilizado:** MiniMax M3 (free)