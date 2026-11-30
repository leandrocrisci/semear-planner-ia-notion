# Planejamento do projeto Semear

Documento de planejamento do projeto **Semear (Avaliação Escolas)**, para publicar no GitHub junto com o Planner e as habilidades. O plano abaixo vem do cronograma Scrum do projeto (6 sprints, 39 itens) e do estado registrado em **26/10/2026**.

## 1. Visão e objetivo

**Semear** é um sistema web de gestão educacional alinhado ao **ODS 4** (Educação de Qualidade) da Agenda 2030. Ele permite cadastrar escolas, endereços, cursos, professores e o perfil dos alunos, avaliar a qualidade das escolas e dos cursos e acompanhar tudo em um mapa e em relatórios.

| Pilar do ODS 4 | Como o sistema apoia |
| --- | --- |
| Acesso | Distância, transporte e zona rural dos alunos |
| Equidade | Comparação entre escolas, regiões e tipos de escola |
| Qualidade | Notas de 1 a 5 para escolas e de 0 a 10 para cursos |

**Objetivo do projeto:** entregar o sistema com cadastros, avaliações, mapa e relatórios publicados na nuvem, com login de administrador e documentação concluída, até **28/10/2026**.

**Privacidade:** os alunos aparecem sem nome. O sistema mostra só indicadores de deslocamento.

## 2. Escopo

| Dentro do escopo | Fora do escopo (por enquanto) |
| --- | --- |
| Cadastros de escolas, endereços, cursos, professores e alunos | Dados oficiais reais de escolas (hoje os dados são fictícios) |
| Avaliações de qualidade (1 a 5) e de cursos (0 a 10) | Testes de desempenho e carga |
| Dashboard com mapa, relatório gerencial e página do ODS 4 | Aplicativo móvel nativo |
| Produtos e pedidos (mini comércio eletrônico para estudo) | Módulo n8n em produção (em aberto) |
| Autenticação de administrador (JWT) e Central de Eventos | |
| Publicação automática (GitHub e Render) e documentação | |

## 3. Tecnologias

| Camada | Tecnologia |
| --- | --- |
| Interface | React, TypeScript e Microsoft Fluent UI |
| API REST | Java 21 e Spring Boot 3.3 |
| Banco de dados | PostgreSQL |
| Mapa e endereços | Google Maps (mapa e Geocoding API), consulta de CEP |
| Automação com IA | n8n e Gemini (geração de dados fictícios) |
| Entrega | GitHub e Render (publicação automática da API e do site) |

## 4. Entregáveis

1. API REST publicada, com endpoints de cadastros, avaliações e autenticação.
2. Interface web publicada, com mapa, relatórios e página do ODS 4.
3. Documentação técnica e Base de Conhecimento (convenções, decisões e armadilhas).
4. Apresentação executiva do produto.
5. Planner no Notion e habilidades de IA (este repositório).

## 5. Papéis

Projeto individual de estudo, com papéis acumulados:

| Papel | Responsabilidade |
| --- | --- |
| Responsável pelo produto | Define o escopo, prioriza o backlog e aceita as entregas |
| Desenvolvedor | Implementa back-end, front-end e integrações |
| Qualidade | Executa os testes de integração e aceitação |
| Documentação | Mantém a Base de Conhecimento e a apresentação |

## 6. Roadmap: 6 sprints

| Sprint | Período | Meta | Planejado | Concluído | % |
| --- | --- | --- | --- | --- | --- |
| S01 - Descoberta e fundação | 01/10 a 04/10 | Produto e arquitetura | 8 d | 8 d | 100,0% |
| S02 - API e dados | 06/10 a 10/10 | API e persistência de dados | 12 d | 12 d | 100,0% |
| S03 - Interface e cadastros | 12/10 a 16/10 | Interface e gestão educacional | 12,5 d | 12,5 d | 100,0% |
| S04 - Avaliações e indicadores | 17/10 a 21/10 | Avaliações e acompanhamento do ODS 4 | 10,5 d | 10,5 d | 100,0% |
| S05 - Suprimentos e segurança | 22/10 a 25/10 | Suprimentos e controle de acesso | 11 d | 7,5 d | 68,2% |
| S06 - Validação e entrega | 25/10 a 28/10 | Qualidade, publicação e documentação | 9 d | 3 d | 33,3% |

```mermaid
gantt
    title Cronograma do Semear (stories por sprint)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section S01 - Descoberta e fundação
    Levantar requisitos e público-alvo :done, t1001, 2026-10-01, 2026-10-04
    Definir arquitetura e modelo de dados :done, t1003, 2026-10-01, 2026-10-04
    section S02 - API e dados
    Implementar esquema e persistência :done, t1101, 2026-10-06, 2026-10-09
    Disponibilizar endpoints de cadastros :done, t1103, 2026-10-06, 2026-10-10
    Implementar avaliações e indicadores de escola :done, t1105, 2026-10-06, 2026-10-09
    section S03 - Interface e cadastros
    Criar estrutura de navegação e identidade visual :done, t1201, 2026-10-12, 2026-10-15
    Construir telas de cadastros educacionais :done, t1203, 2026-10-12, 2026-10-16
    Importar cadastros a partir de planilhas :done, t1205, 2026-10-12, 2026-10-16
    section S04 - Avaliações e indicadores
    Criar telas de avaliação :done, t1301, 2026-10-17, 2026-10-19
    Construir dashboard e relatório gerencial :done, t1303, 2026-10-17, 2026-10-21
    Apresentar contexto e mapa educacional :done, t1305, 2026-10-17, 2026-10-20
    section S05 - Suprimentos e segurança
    Gerenciar produtos e pedidos :done, t1401, 2026-10-22, 2026-10-25
    Proteger operações administrativas com autenticação :done, t1403, 2026-10-22, 2026-10-25
    Integrar automações e auditoria :active, t1405, 2026-10-22, 2026-10-25
    section S06 - Validação e entrega
    Executar testes de integração e aceitação :active, t1501, 2026-10-25, 2026-10-28
    Preparar publicação dos serviços :done, t1503, 2026-10-25, 2026-10-27
    Concluir documentação e apresentação do produto :active, t1505, 2026-10-25, 2026-10-27
```

> O gráfico mostra só as **stories**. As subtarefas (16) fazem parte de cada story. Verde indica concluída; a barra em destaque indica em andamento.

## 7. Backlog por épico

### 1000 · Produto e arquitetura

Sprint: S01 - Descoberta e fundação · Período: 01/10 a 04/10 · Status: Concluído

| ID | Story | Componente | Estimativa | Status |
| --- | --- | --- | --- | --- |
| 1001 | Levantar requisitos e público-alvo | Produto | 3 a 5 dias | Concluído |
| 1003 | Definir arquitetura e modelo de dados | Arquitetura | 3 a 5 dias | Concluído |

### 1100 · API e persistência de dados

Sprint: S02 - API e dados · Período: 06/10 a 10/10 · Status: Concluído

| ID | Story | Componente | Estimativa | Status |
| --- | --- | --- | --- | --- |
| 1101 | Implementar esquema e persistência | Backend | 3 a 4 dias | Concluído |
| 1103 | Disponibilizar endpoints de cadastros | Backend | 4 a 5 dias | Concluído |
| 1105 | Implementar avaliações e indicadores de escola | Backend | 3 a 5 dias | Concluído |

### 1200 · Interface e gestão educacional

Sprint: S03 - Interface e cadastros · Período: 12/10 a 16/10 · Status: Concluído

| ID | Story | Componente | Estimativa | Status |
| --- | --- | --- | --- | --- |
| 1201 | Criar estrutura de navegação e identidade visual | Frontend | 3 a 4 dias | Concluído |
| 1203 | Construir telas de cadastros educacionais | Frontend | 4 a 5 dias | Concluído |
| 1205 | Importar cadastros a partir de planilhas | Integrações | 4 a 5 dias | Concluído |

### 1300 · Avaliações e acompanhamento do ODS 4

Sprint: S04 - Avaliações e indicadores · Período: 17/10 a 21/10 · Status: Concluído

| ID | Story | Componente | Estimativa | Status |
| --- | --- | --- | --- | --- |
| 1301 | Criar telas de avaliação | Frontend | 2 a 3 dias | Concluído |
| 1303 | Construir dashboard e relatório gerencial | Dados e Analytics | 4 a 5 dias | Concluído |
| 1305 | Apresentar contexto e mapa educacional | Frontend | 3 a 4 dias | Concluído |

### 1400 · Suprimentos e controle de acesso

Sprint: S05 - Suprimentos e segurança · Período: 22/10 a 25/10 · Status: Em andamento

| ID | Story | Componente | Estimativa | Status |
| --- | --- | --- | --- | --- |
| 1401 | Gerenciar produtos e pedidos | Frontend | 3 a 4 dias | Concluído |
| 1403 | Proteger operações administrativas com autenticação | Segurança | 3 a 5 dias | Concluído |
| 1405 | Integrar automações e auditoria | Integrações | 3 a 4 dias | Em andamento |

### 1500 · Qualidade, publicação e documentação

Sprint: S06 - Validação e entrega · Período: 25/10 a 28/10 · Status: Em andamento

| ID | Story | Componente | Estimativa | Status |
| --- | --- | --- | --- | --- |
| 1501 | Executar testes de integração e aceitação | Qualidade | 3 a 4 dias | Em andamento |
| 1503 | Preparar publicação dos serviços | DevOps | 3 dias | Concluído |
| 1505 | Concluir documentação e apresentação do produto | Documentação | 2 a 3 dias | Em andamento |

> Premissa do plano: cada subtarefa pertence à story imediatamente anterior no cronograma.

## 8. Situação em 26/10/2026

| Indicador | Valor |
| --- | --- |
| Itens no cronograma | 39 (6 épicos, 17 stories, 16 subtarefas) |
| Concluído (esforço) | 53,5 de 63 dias, ou 84,9% |
| Itens concluídos / em andamento / bloqueados | 30 / 9 / 0 |
| Velocidade média | 8,9 dias por sprint |
| Em aberto | Módulo n8n (2 itens, 3,5 dias de esforço) |

## 9. Riscos principais

Os nove riscos completos estão na base **Obstáculos e Alternativas** do Planner. Os mais relevantes:

| Risco | Alternativa |
| --- | --- |
| Módulo n8n falha em produção | Investigar logs e a URL do webhook; gerar dados fictícios localmente enquanto isso |
| Falta de testes automatizados | Criar testes com Vitest a partir dos casos de referência |
| Mapa em produção com identificador de demonstração | Criar um Map ID de produção no Google Cloud |
| Tabelas largas cortadas no celular | Trocar para rolagem horizontal |
| Dados fictícios no lugar de oficiais | Conectar o workflow a uma API REST oficial |

## 10. Definição de pronto

Uma story só é considerada concluída quando:

- [ ] O código está no repositório, com *commit* e *push* feitos.
- [ ] A funcionalidade foi testada no navegador, nos temas claro e escuro, e no celular.
- [ ] Os erros da API aparecem com mensagem clara e entram na Central de Eventos.
- [ ] Nenhum segredo (chave de API, senha, JWT_SECRET) está no código ou no GitHub.
- [ ] A decisão ou o aprendizado importante foi registrado na Base de Conhecimento.
- [ ] O Status foi atualizado no Planner.

## 11. Qualidade e testes

- Funções puras de agregação, KPIs, regiões e comparação de texto já têm **casos de referência** documentados. A pendência é transformá-los em testes automatizados (Vitest).
- Autenticação: a API devolve 200 com token válido e **401 sem token** (validado com Thunder Client). O front envia o cabeçalho `Authorization` pelo Axios.
- Conferir a compilação (`npm run build`) e as telas nos dois temas antes de cada entrega.

## 12. Publicação e configuração

| Serviço no Render | Tipo |
| --- | --- |
| PostgreSQL | Banco de dados |
| Spring Boot | Web Service |
| React | Static Site |

`JWT_SECRET` e a URL do banco ficam **somente no painel do Render**, fora do GitHub. A chave do Google Maps fica em variável de ambiente (`.env.local`, listado no `.gitignore`). Fluxo: *commit* e `git push` e o Render publica.

## 13. Como organizar o repositório no GitHub

### Branches e commits

- `main`: sempre publicável. Trabalhe em ramos curtos (`feature/nome-da-story`) e abra *pull request*.
- Mensagens de commit no imperativo e em português, por exemplo: `Adiciona login de administrador`.

### Milestones, labels e issues

| Elemento | Uso |
| --- | --- |
| **Milestones** | Uma por sprint (S01 a S06), com a data de fim |
| **Labels** | `componente: Backend`, `componente: Frontend` etc., e `tipo: story` |
| **Issues** | Uma por story, com as subtarefas em lista de verificação |
| **Project (quadro)** | Colunas: A fazer · Em andamento · Em revisão · Concluído |

O arquivo [`issues.csv`](issues.csv) e o script [`scripts/criar_issues.py`](scripts/criar_issues.py) criam tudo isso com a CLI do GitHub (`gh`). Veja a seção seguinte.

## 14. Criar milestones, labels e issues com o script

Requisitos: [GitHub CLI](https://cli.github.com/) instalada e autenticada (`gh auth login`) e Python 3.

```bash
# 1. Simulação (não cria nada, só mostra os comandos)
python scripts/criar_issues.py --repo SEU-USUARIO/NOME-DO-REPOSITORIO

# 2. Execução de verdade
python scripts/criar_issues.py --repo SEU-USUARIO/NOME-DO-REPOSITORIO --executar
```

O script cria as milestones, as labels e as 17 issues. As stories já concluídas são criadas e **fechadas**. Rode primeiro a simulação e confira. Rode a execução **uma vez só**, para não duplicar issues.

## 15. Próximos passos

Pendências e ideias registradas na Base de Conhecimento:

1. Criar testes automatizados com Vitest a partir dos casos de referência.
2. Corrigir a rolagem das tabelas largas no celular.
3. Criar um Map ID de produção no Google Cloud.
4. Clicar numa barra do Relatório (região ou curso) para filtrar a aba Escolas.
5. Tipar os `any` que sobraram no front-end.
6. Resolver o módulo n8n em produção e registrar a investigação.
7. Conectar o workflow a uma API REST oficial para importar dados reais.
8. Criar um componente genérico de tabela, para eliminar código repetido.

## 16. Documentos relacionados

- [README](README.md)
- [Estrutura do Planner](docs/estrutura-do-planner.md)
- [Importar no Notion](docs/importar-no-notion.md)
- [Integração Notion e ChatGPT](docs/integracao-notion-chatgpt.md)
- [Demonstração das habilidades](docs/demonstracao.md)
- [Checklist de entrega](docs/checklist-de-entrega.md)
