# Integrando o Notion ao ChatGPT: passo a passo

Este guia mostra como conectar o Planner do Semear (importado no Notion) ao ChatGPT, testar a conexão e usar as habilidades sem copiar e colar dados. Os menus dos dois serviços mudam com frequência. Quando um nome divergir do que você vê na tela, procure o equivalente.

> **Antes de começar:** a disponibilidade do Notion no ChatGPT depende do seu plano do ChatGPT, da configuração do espaço de trabalho e das permissões da conta do Notion. Se algo não aparecer, veja a seção [Problemas comuns](#8-problemas-comuns).

## 1. O que a integração faz

| Você consegue | Observação |
| --- | --- |
| Pedir ao ChatGPT que **busque, leia, resuma e compare** páginas e bases do Notion | Só enxerga o que a conta conectada pode ver e o que foi autorizado |
| Usar o Planner como **fonte** para as habilidades (revisão semanal, plano, obstáculos) | Evita copiar e colar o plano a cada conversa |
| **Criar ou atualizar** páginas e linhas de bases | Depende do aplicativo ou plugin, das permissões da conta, das configurações do espaço de trabalho e de aprovações. **Confirme com um teste** (passo 5) |

Conectar o Notion **não** dá ao ChatGPT acesso a todas as páginas da organização. Um administrador do ChatGPT também não consegue liberar páginas privadas do Notion: quem decide o acesso são as permissões do próprio Notion.

## 2. Pré-requisitos

- [ ] Conta no ChatGPT, com acesso a **Apps** ou **Plugins** (o nome depende da conta).
- [ ] Conta no Notion (o plano gratuito serve para o Planner).
- [ ] O Planner Semear importado no Notion (veja [importar-no-notion.md](importar-no-notion.md)).
- [ ] Um espaço de trabalho ou uma área **separada e de teste**, só com dados fictícios, para não expor conteúdo pessoal ou confidencial.
- [ ] Navegador no computador (a importação no Notion é feita no computador ou na web, não no celular).

## 3. Passo a passo: conectar o Notion ao ChatGPT

1. Entre no ChatGPT.
2. Abra **Apps** (ou **Plugins**, ou **Configurações > Conectores**, conforme o que aparecer na sua conta).
3. Procure **Notion** e selecione.
4. Clique em **Conectar** (*Connect*). Se o Notion aparecer como plugin, clique em **Instalar plugin** e siga as instruções.
5. Quando aparecer o botão para continuar no Notion (*Continue to Notion*), clique nele e **entre na conta do Notion** que contém o Planner.
6. Na tela de autorização do Notion, **leia qual espaço de trabalho e qual conteúdo** está sendo autorizado e aprove. Se você usa mais de um espaço de trabalho, escolha o que tem o Planner.
7. Volte ao ChatGPT e confirme que o Notion aparece como **conectado**.

## 4. Deixar o Planner acessível

1. No Notion, abra a página **Semear — Planner** e confirme que ela está no espaço de trabalho que você autorizou.
2. Confirme que as nove bases aparecem dentro dela (Objetivos, Plano de Ação, Sprints, Rotina, Obstáculos e Alternativas, Acompanhamento, Base de Conhecimento, Módulos do Sistema e Habilidades).
3. Se o ChatGPT não encontrar a página, o motivo mais comum é a conta ou o espaço de trabalho errados. Abra a página no Notion com **a mesma conta** conectada ao ChatGPT.

## 5. Testar a conexão

Faça os testes na ordem. Para cada um, compare com o resultado esperado, calculado a partir do Planner importado.

| # | Peça ao ChatGPT | Resultado esperado |
| --- | --- | --- |
| 1 | "Procure no Notion a página **Semear — Planner** e liste as bases de dados que ela contém." | As nove bases listadas |
| 2 | "Na base **Plano de Ação**, quantos itens têm Status **Concluído** e quantos **Em andamento**?" | 30 concluídos e 9 em andamento |
| 3 | "Na base **Obstáculos e Alternativas**, liste os que estão **Em aberto** e a alternativa de cada um." | 5 obstáculos em aberto (por exemplo, o módulo n8n em produção e a falta de testes automatizados) |
| 4 | "Resuma a base **Sprints**: qual o % concluído de cada sprint?" | S01 a S04 com 100%, S05 com 68,2% e S06 com 33,3% |
| 5 (escrita, opcional) | "Crie na base **Acompanhamento** uma linha chamada **Teste de conexão** com a data de hoje." | A linha aparece no Notion. Se o ChatGPT disser que não consegue escrever, anote isso: a escrita depende do aplicativo, das permissões e das aprovações. Apague a linha depois do teste |

Se os números não baterem, verifique se as colunas **Status** e **% concluído** foram importadas corretamente (veja o passo de conversão de propriedades em [importar-no-notion.md](importar-no-notion.md)).

## 6. Usar as habilidades no ChatGPT

As seis habilidades estão na pasta [`habilidades/`](../habilidades). Escolha **uma** das formas abaixo, conforme o que a sua conta oferecer:

- **Opção A: recurso de habilidades do ChatGPT (se existir na sua conta).** Crie uma habilidade por arquivo, copiando o **nome**, a **descrição** e as **instruções** do arquivo `.md` correspondente.
- **Opção B: Projeto do ChatGPT.** Crie um projeto chamado "Semear — Planner", cole as **Regras gerais** nas instruções do projeto e anexe os seis arquivos da pasta `habilidades/`. Em cada conversa, diga qual habilidade quer usar.
- **Opção C: colar na conversa.** Cole o texto da habilidade no começo da conversa e depois faça o pedido.

Depois de configurar, **teste cada habilidade** com o exemplo da seção "Exemplo de acionamento" do arquivo. Confira se a resposta segue o formato descrito e se pede confirmação antes de gravar no Notion. Se algo ficar fora do esperado, ajuste a instrução e teste de novo. O roteiro de demonstração está em [demonstracao.md](demonstracao.md).

## 7. Revisão semanal agendada (opcional)

Se a sua conta tiver tarefas agendadas no ChatGPT, crie uma tarefa semanal (por exemplo, domingo à tarde) com este pedido. Se não tiver, rode o mesmo pedido à mão uma vez por semana.

```text
Faça a revisão semanal do Semear usando a habilidade "Revisar o progresso".
Leia no Notion as bases Plano de Ação, Sprints, Obstáculos e Alternativas e Acompanhamento.
Me entregue: situação em uma frase, os números, 3 avanços, 3 riscos, 1 decisão,
ajustes sugeridos e as 3 a 5 prioridades da próxima semana.
Não grave nada no Notion sem a minha confirmação.
```

## 8. Problemas comuns

| Problema | O que verificar |
| --- | --- |
| O Notion não aparece em Apps ou Plugins | O administrador do espaço de trabalho do ChatGPT pode ter restringido o aplicativo ou o seu papel. Confira também se o seu plano oferece o recurso |
| O ChatGPT não encontra a página | A conta do Notion conectada não tem acesso à página, ou o espaço de trabalho autorizado é outro. Abra a página no Notion com a mesma conta |
| O Notion pede autorização de novo | Reconecte o aplicativo e repita o pedido |
| Há vários espaços de trabalho no Notion | Autorize o espaço de trabalho que contém o Planner |
| O ChatGPT lê, mas não grava | A escrita depende do aplicativo ou plugin, das permissões da conta, das configurações do espaço de trabalho e de aprovações. Use a leitura e grave manualmente, ou peça o texto pronto para colar |
| As respostas do Notion AI ficam curtas ou param | A IA do Notion tem limite de uso no plano gratuito. Prefira um pedido detalhado a muitas mensagens curtas |

## 9. Segurança e privacidade

- Use um espaço de trabalho de teste, com **dados fictícios**. Não conecte um espaço de trabalho com informações pessoais ou confidenciais.
- Revise o que está sendo autorizado antes de aprovar a conexão.
- Não guarde senhas, chaves de API ou segredos em páginas do Notion.
- Peça confirmação antes de qualquer gravação (as habilidades já fazem isso).
- Ao terminar o projeto, desconecte o Notion (seção seguinte).

## 10. Desconectar

1. No ChatGPT, abra **Apps** ou **Plugins**, selecione **Notion** e use a opção de desconectar. Se o Notion estiver instalado como plugin, use a opção de desinstalar ou de gerenciar a conexão.
2. Revise também as conexões nas configurações do Notion, para remover a autorização da conta (o nome do menu pode variar).
3. Para conectar outra conta ou outro espaço de trabalho, desconecte a atual e refaça a autorização.

## 11. Evidências para o portfólio

Tire estes prints e guarde em `imagens/prints/` (veja o [checklist de entrega](checklist-de-entrega.md)):

1. O Planner no Notion (página inicial e duas bases, como Plano de Ação em quadro e Sprints).
2. O ChatGPT com o Notion conectado, **sem mostrar e-mail, nome ou endereço do espaço de trabalho**.
3. Uma habilidade respondendo, com a resposta completa.
4. O resultado gravado no Notion (por exemplo, a linha criada em Acompanhamento).

## Fontes oficiais

- OpenAI, *Notion app and setup in ChatGPT*: https://help.openai.com/en/articles/12532955-notion-app-and-setup-in-chatgpt
- Notion, *Import data into Notion*: https://www.notion.com/help/import-data-into-notion

## Regra de Nomenclatura

Regra de nomenclatura para opções de seleção: não use vírgulas dentro dos nomes das opções. A integração do Notion interpreta vírgulas como separadores na atualização da lista, então uma opção como “Qualidade, publicação e documentação” impede a alteração do campo. Prefira nomes sem vírgula, como “Qualidade e documentação”. Ao atualizar a lista, preserve todas as opções existentes que ainda devem ser usadas e confira os registros após renomear uma opção.
