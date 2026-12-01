# semear-planner-ia-notion

**Um assistente de planejamento com IA: um Planner no Notion e habilidades reutilizáveis, aplicados ao projeto Semear (estudo de caso).**

Autor: Leandro Crisci

> Projeto acadêmico. O estudo de caso usa o plano de um sistema de estudo (Semear). Não há dados pessoais ou confidenciais, e os dados do sistema são fictícios.

## Sumário

1. [O problema e o diferencial](#1-o-problema-e-o-diferencial)
2. [Recursos usados e por quê](#2-recursos-usados-e-por-quê)
3. [Instruções aplicadas](#3-instruções-aplicadas)
4. [Estrutura do Planner](#4-estrutura-do-planner)
5. [Habilidades](#5-habilidades)
6. [Demonstração prática](#6-demonstração-prática)
7. [Como usar](#7-como-usar)
8. [Estrutura do repositório](#8-estrutura-do-repositório)
9. [Checklist de entrega](#9-checklist-de-entrega)

## 1. O problema e o diferencial

**O problema.** Quem tem um objetivo grande (estudar, mudar de carreira, tocar um projeto) costuma travar em três pontos: não sabe por onde começar, o plano não cabe na rotina e ninguém acompanha o que foi feito. Depois de algumas semanas, o plano vira um documento esquecido.

**O que o assistente resolve.** Ele transforma um objetivo em um plano de ação, encaixa o plano na rotina, antecipa obstáculos, acompanha o avanço e registra decisões. Tudo fica em um Planner no Notion, que o assistente lê e atualiza com a sua confirmação.

**O diferencial.**

- **Método reutilizável.** As habilidades são instruções escritas uma vez e valem para **qualquer objetivo**. Você não repete o prompt a cada conversa.
- **Testado em um plano real.** O Planner de exemplo vem de um cronograma Scrum de verdade: 6 sprints, 39 itens, estado medido em 26/10/2026 (84,9% concluído).
- **Obstáculos com plano B.** Cada risco tem sinal de alerta e alternativa acionável, e não só uma lista de preocupações.
- **Memória do projeto.** Uma base de conhecimento guarda decisões, convenções e armadilhas, para o próximo objetivo já começar com o método pronto.
- **Confirmação antes de gravar.** Nenhuma habilidade altera o Planner sem a sua aprovação.

### O caso de estudo: Semear

**Semear (Avaliação Escolas)** é um sistema web alinhado ao **ODS 4** (Educação de Qualidade). Ele cadastra escolas, cursos, professores e o perfil dos alunos, avalia a qualidade das escolas (nota de 1 a 5) e dos cursos (de 0 a 10) e mostra tudo em um mapa e em relatórios. Stack: React com Fluent UI, API REST em Java 21 e Spring Boot 3.3, PostgreSQL, Google Maps, n8n com Gemini, GitHub e Render. O plano completo está em [PLANEJAMENTO.md](PLANEJAMENTO.md).

## 2. Recursos usados e por quê

| Recurso | Para quê | Por que escolhi |
| --- | --- | --- |
| **Notion: bases de dados** | Guardar objetivos, plano, rotina, obstáculos e revisões | Uma mesma base vira quadro, linha do tempo ou tabela, sem duplicar dados |
| **Notion: relações** | Ligar plano, sprints, objetivos e obstáculos | Permitem calcular o avanço e achar o que está ligado a quê |
| **Notion: páginas e visões** | Página inicial e visões por status, data e sprint | Dão uma leitura rápida do que importa na semana |
| **Notion AI e habilidades** | Aplicar o método dentro do Notion | A IA trabalha perto dos dados; funciona no plano gratuito, com limite de uso |
| **ChatGPT com o aplicativo do Notion** | Ler o Planner e preparar a revisão semanal sem copiar e colar | Permite conversar sobre o plano e gerar a próxima semana a partir dos dados |
| **Markdown e GitHub** | Documentar o método e versionar as instruções | As habilidades ficam como arquivos de texto: fáceis de revisar, melhorar e reutilizar em outra ferramenta |

O passo a passo para conectar os dois está em [docs/integracao-notion-chatgpt.md](docs/integracao-notion-chatgpt.md).

## 3. Instruções aplicadas

Todas as habilidades seguem a mesma estrutura: **Descrição, Quando acionar, Instruções para a IA, Formato da resposta, Regras gerais e Exemplo de acionamento**. As regras gerais valem para todas:

- Responder em português do Brasil, com frases curtas.
- **Não inventar dados**: se faltar algo importante, perguntar; se for secundário, assumir e **marcar como suposição**.
- No máximo **uma rodada de perguntas**, com no máximo cinco perguntas, sem repetir o que já foi respondido.
- **Mostrar o que vai gravar e pedir confirmação** antes de alterar o Planner.
- Nunca pedir nem registrar dados pessoais, senhas ou chaves de API.
- Ser honesto sobre atrasos e riscos.
- Terminar sempre com o **próximo passo**.

## 4. Estrutura do Planner

![Estrutura do Planner Semear](imagens/estrutura-planner.png)

| Base | Para que serve | Registros no exemplo |
| --- | --- | --- |
| **Objetivos** | O que se quer alcançar e como saber que deu certo | 3 |
| **Plano de Ação** | Épicos, stories e subtarefas com estimativa e status | 39 |
| **Sprints** | Ciclos curtos com meta e avanço | 6 |
| **Rotina** | Blocos semanais que encaixam o plano na agenda | 6 |
| **Obstáculos e Alternativas** | Riscos, sinais de alerta e plano B | 9 |
| **Acompanhamento** | Revisões de ciclo e semanais | 7 |
| **Base de Conhecimento** | Decisões, convenções e armadilhas | 118 |
| **Módulos do Sistema** | Mapa das telas do Semear (estudo de caso) | 15 |
| **Habilidades** | Índice das instruções para a IA | 6 |

**Relações:** Plano de Ação → Objetivos, Sprints e ele mesmo (épico); Obstáculos → Plano de Ação; Acompanhamento → Sprints.

Detalhes de todas as propriedades: [docs/estrutura-do-planner.md](docs/estrutura-do-planner.md).

## 5. Habilidades

As cinco primeiras seguem o método da Trilha. A sexta é uma evolução própria.

| # | Habilidade | Descrição | O que ela faz |
| --- | --- | --- | --- |
| 1 | [Esclarecer e registrar o objetivo](habilidades/01-esclarecer-e-registrar-o-objetivo.md) | Transforma uma ideia solta em um objetivo claro | Reformula em uma frase, pergunta só o que falta, propõe critério de sucesso e registra em **Objetivos** |
| 2 | [Transformar o objetivo em plano de ação](habilidades/02-transformar-o-objetivo-em-plano-de-acao.md) | Quebra o objetivo em marcos, tarefas e subtarefas | Estima em dias, agrupa em ciclos curtos, respeita a capacidade e registra em **Plano de Ação** e **Sprints** |
| 3 | [Adaptar o plano à rotina](habilidades/03-adaptar-o-plano-a-rotina.md) | Encaixa o plano nos horários reais | Compara carga e horas livres, usa no máximo 80% do tempo, avisa de sobrecarga com três opções e registra em **Rotina** |
| 4 | [Antecipar obstáculos e definir alternativas](habilidades/04-antecipar-obstaculos-e-definir-alternativas.md) | Prevê o que pode travar | Lista obstáculos específicos, mede probabilidade e impacto, define plano B e registra em **Obstáculos e Alternativas** |
| 5 | [Revisar o progresso](habilidades/05-revisar-o-progresso.md) | Mede o avanço e prepara a semana | Calcula % concluído e velocidade, destaca 3 avanços, 3 riscos e 1 decisão e registra em **Acompanhamento** |
| 6 | [Registrar decisões e aprendizados](habilidades/06-registrar-decisoes-e-aprendizados.md) *(extra)* | Guarda o "porquê" das decisões | Escreve registros curtos e encontráveis na **Base de Conhecimento** |

> **Status dos testes reais (30/11/2026):** as seis habilidades foram executadas com registros confirmados no Notion. A tabela em [docs/demonstracao.md](docs/demonstracao.md) lista os resultados e links. `evidencias/` contém as capturas dos resultados salvos pelas habilidades 4–6 e dos testes de integração.

## 6. Demonstração prática

O objetivo usado é **"Entregar o sistema Semear"**. A página [docs/demonstracao.md](docs/demonstracao.md) mostra, para cada habilidade, o pedido, o formato de resposta esperado e onde o resultado é registrado.

Resumo do estado do plano que a habilidade de revisão lê (26/10/2026):

| Indicador | Valor |
| --- | --- |
| Concluído (esforço) | 53,5 de 63 dias, ou 84,9% |
| Itens concluídos / em andamento / bloqueados | 30 / 9 / 0 |
| Velocidade média | 8,9 dias por sprint |
| Risco em aberto mais importante | Módulo n8n em produção |

> As respostas de exemplo em `docs/demonstracao.md` continuam ilustrativas para o objetivo Semear original; a tabela final registra os seis testes reais do objetivo de controle de edição e aponta para os registros no Notion. As capturas das saídas reais das habilidades 4–6 estão em `evidencias/`.

## 7. Como usar

1. **Importe o Planner no Notion:** [docs/importar-no-notion.md](docs/importar-no-notion.md). Os arquivos estão na pasta [`notion/`](notion).
2. **Conecte o Notion ao ChatGPT:** [docs/integracao-notion-chatgpt.md](docs/integracao-notion-chatgpt.md).
3. **Configure as habilidades** a partir da pasta [`habilidades/`](habilidades) e teste uma por uma.
4. **Troque o objetivo:** apague os dados do Semear e acione a habilidade 1 com o seu próprio objetivo. O método já está pronto.
5. **Organize o projeto no GitHub:** [PLANEJAMENTO.md](PLANEJAMENTO.md) traz o roteiro de milestones, labels e issues, com script de apoio.

## 8. Estrutura do repositório

```text
semear-planner-ia-notion/
├── README.md                  Apresentação do assistente (este arquivo)
├── PLANEJAMENTO.md            Planejamento do projeto Semear
├── issues.csv                 Stories do plano, prontas para virar issues
├── docs/
│   ├── integracao-notion-chatgpt.md
│   ├── importar-no-notion.md
│   ├── estrutura-do-planner.md
│   ├── demonstracao.md
│   └── checklist-de-entrega.md
├── habilidades/               As seis habilidades (instruções para a IA)
├── notion/                    Bases do Planner em CSV
├── imagens/                   Diagrama do Planner
├── evidencias/                Capturas dos testes de integração e das habilidades
├── scripts/criar_issues.py    Cria milestones, labels e issues com a CLI do GitHub
└── .github/ISSUE_TEMPLATE/    Modelo de issue
```

## 9. Checklist de entrega

Veja a lista completa em [docs/checklist-de-entrega.md](docs/checklist-de-entrega.md). Os pontos que mais pesam:

- [x] As seis habilidades foram testadas; a demonstração lista os resultados reais e links para os registros no Notion.
- [ ] Nenhum print traz dado pessoal ou confidencial.
- [ ] Toda imagem citada existe e abre.
- [ ] O link enviado é o do repositório, e não o de um arquivo dentro dele.
- [ ] O repositório está na sua conta, abre sem login e tem nome em minúsculas e sem acento.

