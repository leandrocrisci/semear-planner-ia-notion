# Estrutura do Planner

![Estrutura do Planner Semear](../imagens/estrutura-planner.png)

O Planner tem as **quatro partes** pedidas pelo desafio (plano de ação, rotina, obstáculos e acompanhamento), mais uma base de objetivos, uma base de conhecimento e duas bases de apoio.

| Parte do desafio | Base | Para que serve |
| --- | --- | --- |
| Objetivo | **Objetivos** | Registra o que se quer alcançar e como saber que deu certo |
| Plano de ação | **Plano de Ação** e **Sprints** | Divide o objetivo em épicos, stories e subtarefas, agrupadas em ciclos |
| Rotina | **Rotina** | Encaixa o plano nos horários reais da semana |
| Obstáculos | **Obstáculos e Alternativas** | Antecipa o que pode travar e define o plano B |
| Acompanhamento | **Acompanhamento** | Guarda a revisão de cada ciclo e da semana |
| Memória (extra) | **Base de Conhecimento** | Decisões, convenções, armadilhas e aprendizados |
| Apoio | **Módulos do Sistema** | Mapa das 15 telas do Semear (estudo de caso) |
| Apoio | **Habilidades** | Índice das seis instruções para a IA |

## Propriedades por base

### Objetivos
Objetivo (título), Área, Descrição, Critério de sucesso, Prazo, Prioridade, Status.

### Plano de Ação
Item (título), ID, Tipo (Epic, Story, Sub-task), Épico, Sprint, Componente, Início, Fim, Prazo médio (texto), Mín (dias), Máx (dias), Média (dias), Status, Esforço (dias), Objetivo.

### Sprints
Sprint (título), Meta (épico), Início, Fim, Itens, Stories, Planejado (dias), Concluído (dias), Em aberto (dias), % concluído, Status.

### Rotina
Bloco (título), Dias, Período, Duração (h), Tipo, Foco, Sprint ou componente, Origem.

### Obstáculos e Alternativas
Obstáculo (título), Categoria, Probabilidade, Impacto, Sinal de alerta, Alternativa (plano B), Status, Item do plano relacionado, Origem.

### Acompanhamento
Revisão (título), Data, Sprint, % concluído, Esforço (concluído de planejado), Avanços, Bloqueios, Decisão ou próxima ação, Tipo.

### Base de Conhecimento
Título, Nº, Seção, Subseção, Tipo (Texto, Registro ou Nota), Conteúdo.

### Módulos do Sistema
Módulo (título), Rota, Seção do menu, Descrição, Acesso.

### Habilidades
Habilidade (título), Etapa do método, Descrição, Quando acionar, Bases usadas, Status do teste, Arquivo.

## Relações

| De | Propriedade | Para |
| --- | --- | --- |
| Plano de Ação | Objetivo | Objetivos |
| Plano de Ação | Sprint | Sprints |
| Plano de Ação | Épico | Plano de Ação (autorrelação) |
| Obstáculos e Alternativas | Item do plano relacionado | Plano de Ação |
| Acompanhamento | Sprint | Sprints |

## Por que esta estrutura

- **Um plano, vários olhares.** A mesma base Plano de Ação vira quadro (status), linha do tempo (datas) e tabela por sprint, sem duplicar dados.
- **Relações curtas.** Só cinco relações, todas úteis para as habilidades: o plano aponta para o objetivo e para o ciclo; obstáculos e revisões apontam para o plano e para os ciclos.
- **Memória separada.** A Base de Conhecimento guarda o "porquê" das decisões sem poluir o plano.
