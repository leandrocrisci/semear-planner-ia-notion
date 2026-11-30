# Importar o Planner Semear no Notion

O pacote `semear-notion-import.zip` traz as bases de dados em **CSV** e as páginas em **Markdown**. A importação é feita no **computador ou no navegador** (o Notion não importa pelo celular). O plano gratuito aceita arquivos de até 5 MB, e todos os arquivos deste pacote são bem menores.

## 1. Importar

**Opção A: arquivo ZIP (mais rápida)**

1. No Notion, abra **Configurações > Importar** (ou digite `/` em uma página e procure o importador).
2. Escolha a opção de arquivo **ZIP** (o nome pode aparecer como "Markdown e CSV").
3. Envie o arquivo `semear-notion-import.zip`.
4. Aguarde. Você pode acompanhar o andamento na aba de importações em andamento.

**Opção B: arquivo por arquivo (se o ZIP falhar)**

1. Importe cada `.csv` pela opção **CSV**. Cada arquivo vira uma base de dados.
2. Importe as páginas `.md` pela opção **Texto e Markdown**.
3. Crie uma página chamada **Semear — Planner** e arraste as bases e páginas para dentro dela.

## 2. Conferir o que entrou

| Base | Registros esperados |
| --- | --- |
| Objetivos | 3 |
| Plano de Ação | 39 (6 épicos, 17 stories, 16 subtarefas) |
| Sprints | 6 |
| Rotina | 6 |
| Obstáculos e Alternativas | 9 |
| Acompanhamento | 7 |
| Base de Conhecimento | 118 |
| Módulos do Sistema | 15 |
| Habilidades | 6 |

## 3. Ajustar o tipo das propriedades

O Notion pode importar algumas colunas como texto. Para mudar, clique no nome da coluna, escolha **Editar propriedade** e troque o tipo. O Notion converte os valores existentes.

| Base | Propriedade | Tipo recomendado |
| --- | --- | --- |
| Plano de Ação | Tipo, Épico, Componente, Status | Seleção |
| Plano de Ação | Início, Fim | Data |
| Plano de Ação | Mín, Máx, Média, Esforço | Número |
| Sprints | Início, Fim | Data |
| Sprints | Itens, Stories, Planejado, Concluído, Em aberto | Número |
| Sprints | % concluído | Número (formato porcentagem) |
| Sprints | Status | Seleção |
| Objetivos | Área, Prioridade, Status | Seleção |
| Objetivos | Prazo | Data |
| Rotina | Tipo, Origem | Seleção |
| Rotina | Duração (h) | Número |
| Obstáculos e Alternativas | Categoria, Probabilidade, Impacto, Status, Origem | Seleção |
| Acompanhamento | Data | Data |
| Acompanhamento | % concluído | Número (formato porcentagem) |
| Acompanhamento | Tipo | Seleção |
| Base de Conhecimento | Seção, Tipo | Seleção |
| Habilidades | Etapa do método, Status do teste | Seleção |

## 4. Criar as relações entre as bases

As relações não vêm prontas na importação: as colunas chegam como texto com o **nome exato** do item de destino. Para cada linha da tabela, mude o tipo da propriedade para **Relação**, escolha a base de destino e confira se os vínculos foram criados. Os itens que não casarem pelo nome precisam ser ligados à mão.

| Base de origem | Propriedade | Base de destino |
| --- | --- | --- |
| Plano de Ação | Objetivo | Objetivos |
| Plano de Ação | Sprint | Sprints |
| Plano de Ação | Épico | Plano de Ação (a própria base) |
| Obstáculos e Alternativas | Item do plano relacionado | Plano de Ação |
| Acompanhamento | Sprint | Sprints (a linha "Todas" fica sem vínculo) |

Dica: depois de criar a relação **Sprint** no Plano de Ação, ative a relação reversa. Na base Sprints, adicione um **rollup** que some o **Esforço (dias)** dos itens concluídos e você terá o avanço calculado sozinho.

## 5. Criar as visões

| Base | Visão | Como configurar |
| --- | --- | --- |
| Plano de Ação | Quadro por status | Visão em quadro, agrupada por **Status** |
| Plano de Ação | Linha do tempo | Visão de linha do tempo, usando **Início** e **Fim** |
| Plano de Ação | Por sprint | Tabela agrupada por **Sprint** |
| Obstáculos e Alternativas | Quadro de risco | Quadro agrupado por **Status** |
| Rotina | Semana | Tabela ordenada por dia, ou calendário se você incluir datas |
| Acompanhamento | Histórico | Tabela ordenada por **Data**, mais recente primeiro |

## 6. Usar as habilidades

As habilidades chegam como páginas dentro de **Habilidades**. Siga a Trilha para configurá-las no Notion AI, ou use o passo a passo de [integração com o ChatGPT](integracao-notion-chatgpt.md). Lembre-se de que a IA do Notion tem limite de uso no plano gratuito.

## 7. Se algo der errado

| Sintoma | O que fazer |
| --- | --- |
| Acentos aparecem quebrados | Os arquivos estão em UTF-8. Reimporte pelo Notion (e não abra e salve o CSV no Excel antes) |
| Datas importadas como texto | Troque o tipo da propriedade para **Data**. O formato dos arquivos é AAAA-MM-DD |
| Relação não vinculou alguns itens | Confira se o nome é idêntico (maiúsculas, acentos e espaços) e ligue os restantes à mão |
| O ZIP falha | Use a opção B, importando arquivo por arquivo |

## Sobre os dados

Este Planner é um **material acadêmico**. O conteúdo vem do plano e da documentação do projeto Semear e **não contém dados pessoais**: os alunos do sistema não têm nome, só indicadores de deslocamento.
