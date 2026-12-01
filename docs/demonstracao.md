# Demonstração prática: o Semear como estudo de caso

Esta página mostra como cada habilidade é acionada com o objetivo **"Entregar o sistema Semear"**. Os números vêm do Planner importado.

> **Sobre esta demonstração:** as seções 1–6 acima são exemplos ilustrativos para o objetivo “Entregar o sistema Semear”. Os seis testes reais foram executados em 30/11/2026 para o objetivo “Implementar segurança para controlar a edição no Semear”; os respectivos registros do Planner estão ligados na tabela ao final. `evidencias/` contém capturas dos resultados salvos pelas habilidades 4–6 e dos testes de integração.

---

## 1. Esclarecer e registrar o objetivo

**Pedido**

> Quero entregar o sistema Semear, um sistema de avaliação de escolas alinhado ao ODS 4. Me ajude a registrar esse objetivo.

**Resposta esperada (exemplo)**

- **Objetivo em uma frase:** Entregar o sistema Semear, uma aplicação web de avaliação de escolas alinhada ao ODS 4, publicada na nuvem.
- **Critério de sucesso:** cadastros, avaliações, mapa e relatórios funcionando em produção, com login de administrador e publicação automática a partir do GitHub.
- **Prazo:** 28/10/2026 *(suposição: fim da sexta sprint; confirme)*.
- **Restrições conhecidas:** aulas à noite de segunda a quinta; uso de ferramentas gratuitas.
- **Registro sugerido:** Objetivo = "Entregar o sistema Semear" · Área = Estudo · Prioridade = Alta · Status = Não iniciado.
- **Próximo passo:** confirme o registro e depois acione "Transformar o objetivo em plano de ação".

**Onde registrar:** base **Objetivos**.
**Print real:** *(adicione aqui o nome do arquivo, por exemplo `imagens/prints/habilidade-01.png`)*

---

## 2. Transformar o objetivo em plano de ação

**Pedido**

> Monte o plano de ação do objetivo "Entregar o sistema Semear", com 6 ciclos curtos, começando em 01/10/2026.

**Resposta esperada (exemplo)**

- **Resumo:** 6 épicos, 17 stories e 16 subtarefas, em 6 sprints, com 63 dias de esforço planejado (soma das stories).

| Sprint | Período | Meta |
| --- | --- | --- |
| S01 Descoberta e fundação | 01/10 a 04/10 | Requisitos, arquitetura e modelo de dados |
| S02 API e dados | 06/10 a 10/10 | Persistência, endpoints de cadastros e avaliações de escola |
| S03 Interface e cadastros | 12/10 a 16/10 | Navegação, telas de cadastros e importação de planilhas |
| S04 Avaliações e indicadores | 17/10 a 21/10 | Telas de avaliação, dashboard, relatório gerencial e mapa |
| S05 Suprimentos e segurança | 22/10 a 25/10 | Produtos e pedidos, autenticação e automações |
| S06 Validação e entrega | 25/10 a 28/10 | Testes, tratamento de erros, publicação e documentação |

- **Dependências importantes:** a API (S02) precisa estar pronta antes das telas (S03 e S04); a autenticação (S05) vem antes da publicação (S06).
- **Suposições:** sub-tarefas pertencem à story imediatamente anterior.
- **Próximo passo:** confirme para gravar nas bases Plano de Ação e Sprints.

**Onde registrar:** bases **Plano de Ação** e **Sprints**.
**Print real:** *(adicione aqui)*

---

## 3. Adaptar o plano à rotina

**Pedido**

> Tenho aula à noite de segunda a quinta. Encaixe o que falta da sprint 6 do Semear nos meus outros horários.

**Resposta esperada (exemplo)**

- **Capacidade da semana:** 11 h livres (prática de back-end 3 h, front-end 3 h, integrações 2 h, revisão 1 h e registro rápido 2 h). Com 20% de margem, restam cerca de 8,8 h.
- **Suposição (confirme):** 1 dia de esforço do plano equivale a cerca de 2 h de trabalho líquido.
- **Carga restante da S06:** 6 dias de esforço, cerca de 12 h. Cabe em cerca de 1,4 semana.
- **Alerta:** não cabe numa semana só. Três opções: (1) esticar o prazo em meio ciclo; (2) mover a revisão de conteúdo e materiais (1506) para a semana seguinte; (3) aumentar em 2 h o bloco de sábado. **Recomendação:** opção 2.

**Semana 1** (8 h, dentro da margem):

| Bloco | Dias | Período | Duração | Foco |
| --- | --- | --- | --- | --- |
| Prática do front-end | Sábado | Manhã | 3 h | Tratar erros da API e mensagens ao usuário |
| Prática do back-end | Sexta | Manhã | 3 h | Testes de integração e aceitação |
| Integrações e automações | Sábado | Tarde | 2 h | Verificar saúde após a publicação |

- **Próximo passo:** confirme a opção 2 para gravar os blocos na base Rotina.

**Onde registrar:** base **Rotina**.
**Print real:** *(adicione aqui)*

---

## 4. Antecipar obstáculos e definir alternativas

**Pedido**

> Antecipe os obstáculos da sprint de publicação do Semear (deploy, segurança e testes) e proponha alternativas.

**Resposta esperada (exemplo)**

| Obstáculo | Prob. | Impacto | Sinal de alerta | Alternativa (plano B) |
| --- | --- | --- | --- | --- |
| Módulo n8n falha em produção | Alta | Médio | O workflow não grava na API publicada | Gerar dados fictícios executando o workflow localmente |
| Falta de testes automatizados | Média | Alto | Ajustes quebram funções de agregação sem aviso | Criar testes (Vitest) a partir dos casos de referência |
| Mapa em produção com identificador de demonstração | Média | Baixo | O mapa usa DEMO_MAP_ID | Criar um Map ID de produção |
| Tabelas largas cortadas no celular | Alta | Baixo | O DataGrid não rola na horizontal | Trocar para rolagem horizontal |
| Segredo ausente no deploy | Baixa | Alto | A API não sobe depois do deploy | Conferir JWT_SECRET e a URL do banco no painel do serviço |

- **Próximo passo:** confirme para gravar na base Obstáculos e Alternativas.

**Onde registrar:** base **Obstáculos e Alternativas**.
**Print real:** *(adicione aqui)*

---

## 5. Revisar o progresso

**Pedido**

> Faça a revisão semanal do Semear com base no Plano de Ação e nas Sprints.

**Resposta esperada (exemplo)**

- **Situação:** no ritmo, com a última sprint em andamento.
- **Números:** 84,9% concluído (53,5 de 63 dias); 30 itens concluídos e 9 em andamento; 0 bloqueados; velocidade média de 8,9 dias por sprint.
- **3 avanços:** autenticação e autorização concluídas; fluxo de suprimentos integrado à API; publicação dos serviços concluída.
- **3 riscos:** módulo n8n em aberto; ausência de testes automatizados; tabelas largas no celular.
- **1 decisão:** manter o n8n dentro da entrega ou tratá-lo como melhoria futura?
- **Prioridades da semana:** 1) testes de integração e aceitação; 2) tratamento de erros da API; 3) verificação pós-publicação; 4) documentação e apresentação.
- **Registro sugerido:** linha em Acompanhamento, tipo "Revisão geral".

**Onde registrar:** base **Acompanhamento**.
**Print real:** *(adicione aqui)*

---

## 6. Registrar decisões e aprendizados (habilidade extra)

**Pedido**

> Registre a decisão de calcular a média da região pela média das notas das escolas, com aviso de amostra pequena.

**Resposta esperada (exemplo)**

- **Título:** Média por região: cada escola pesa igual
- **Seção / Tipo:** 5. Decisões e o porquê · Decisão
- **Conteúdo:** a média da região é a média das notas médias das escolas avaliadas, e cada escola pesa igual, independentemente do número de avaliações. Com menos de 3 escolas avaliadas, a tela mostra "amostra pequena".
- **Alternativa descartada:** média ponderada pelo número de avaliações (deixaria uma escola muito avaliada dominar a região).
- **Relações:** item "Construir dashboard e relatório gerencial".

**Onde registrar:** base **Base de Conhecimento**.
**Print real:** *(adicione aqui)*

---

## Registro dos testes reais

Preencha depois de testar.

| Habilidade | Data do teste | Funcionou como esperado? | O que ajustei na instrução |
| --- | --- | --- | --- |
| 1. Esclarecer e registrar o objetivo | 30/11/2026 | Sim; objetivo e critério confirmados no Notion ([registro](https://app.notion.com/p/42840a50be25816b9815dd8364398c13)) | Pediu os dados essenciais antes de gravar |
| 2. Transformar o objetivo em plano de ação | 30/11/2026 | Sim; plano salvo no Notion ([Plano de Ação](https://app.notion.com/p/42840a50be2581dbae63f59479c00496), [Sprints](https://app.notion.com/p/42840a50be2581e5aa1dec40ed8b2976)) | Corrigida a regra de nomenclatura: opções Select não devem conter vírgulas |
| 3. Adaptar o plano à rotina | 30/11/2026 | Sim; rotina confirmada e salva ([Rotina](https://app.notion.com/p/42840a50be25814a9791f767e6e2919e)) | Ajustou o cronograma após identificar divergência entre estimativa da história e subtarefas |
| 4. Antecipar obstáculos e definir alternativas | 30/11/2026 | Sim; cinco obstáculos salvos como “Em aberto” ([base](https://app.notion.com/p/42840a50be2581128438d35ccaebcfad), [captura](../evidencias/habilidade-04-permissoes.png)) | Marcou hipóteses de segurança como riscos a validar, não falhas confirmadas |
| 5. Revisar o progresso | 30/11/2026 | Sim; revisão geral salva em Acompanhamento ([registro](https://app.notion.com/p/42940a50be25814180abecd49cde51b4), [captura](../evidencias/habilidade-05-revisao-progresso.png)) | Separou esforço por histórias de contagens de itens e preservou status sem evidência de conclusão |
| 6. Registrar decisões e aprendizados | 30/11/2026 | Sim; nota salva na Base de Conhecimento ([registro](https://app.notion.com/p/42940a50be258168afd9f7ca71c69753), [captura](../evidencias/habilidade-06-nota-aprendizado.png)) | Mapeou “Armadilha conhecida” para o tipo “Nota” disponível na base |

As imagens em `evidencias/` registram os testes de conexão e leitura/escrita no Notion. Os registros vinculados acima comprovam as gravações dos seis testes reais; as capturas das habilidades 4–6 mostram os resultados salvos no Notion, não a conversa do assistente.
