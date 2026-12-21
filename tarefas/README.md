# Tarefas

É por aqui que as três pessoas e seus agentes se coordenam. Cada tarefa é um arquivo, tem um branch e vira um pull request.

## Ciclo

| Etapa | O que fazer | Como os outros ficam sabendo |
|---|---|---|
| 1. Ver | `python scripts/equipe.py listar` | |
| 2. Pegar | `python scripts/equipe.py pegar 002 Ana` | O branch `tarefa/002` aparece no GitHub |
| 3. Fazer | Editar só os arquivos listados na tarefa | Commits enviados ao branch |
| 4. Passar | Preencher **Passagem**, mudar para `situacao: concluida` e rodar `python scripts/equipe.py verificar` | |
| 5. Integrar | Commit e `git push`: o GitHub abre o pull request, verifica e faz o merge sozinho | A tarefa aparece como concluída |

A existência do branch no GitHub **é** a reserva. Se duas pessoas pegarem a mesma tarefa ao mesmo tempo, o GitHub aceita a primeira e recusa a segunda.

**Marcar `situacao: concluida` e enviar equivale a publicar na `main`.** Antes disso, a pessoa responsável lê o texto e, se houver `revisor`, espera o aval dele. O merge não acontece se a verificação acusar erro, se houver conflito ou se o branch alterar arquivos que não são da tarefa; o motivo aparece na aba *Actions*.

`situacao: concluida` só vale para o grupo depois do merge, quando chega à `main`.

## Campos

- `depende`: números das tarefas que precisam terminar antes, separados por vírgula (`001, 003`).
- `arquivos`: o que a tarefa pode editar, separado por vírgula. Tarefas simultâneas não devem ter arquivos em comum.
- `responsavel`: preenchido pelo comando `pegar`.
- `revisor`: quem vai revisar; não pode ser o responsável.

## Situações comuns

- **Criar tarefa:** copie `_modelo.md` com o próximo número e envie em um pull request. Ela só pode ser pega depois do merge.
- **Dúvida para outra pessoa:** abra uma *issue* no GitHub citando a tarefa. Se a resposta virar decisão, registre-a no `PLANO.md`.
- **Desistir:** avise o grupo e apague o branch `tarefa/NNN` no GitHub. O que estiver só nele será perdido.
- **Sem Python:** crie o branch `tarefa/NNN` a partir da `main`, preencha `responsavel`, faça commit e `git push -u origin tarefa/NNN`. Se o envio for recusado, a tarefa já tem dono.

- **Corrigir algo já integrado:** crie uma tarefa nova. Para desfazer, use o botão *Revert* no pull request.
- **Mudar regras, scripts ou outros arquivos fora de tarefas:** use um branch com outro nome e faça o pull request e o merge à mão.

## De onde vem este modelo

- Reserva de tarefa pelo Git: [Anthropic, Building a C compiler](https://www.anthropic.com/engineering/building-c-compiler)
- Tarefas em Markdown, com critérios de aceite e um pull request cada: [Backlog.md](https://github.com/MrLesk/Backlog.md)
- Responsável, dependências e nota de passagem: [kanban-md](https://github.com/antopolskiy/kanban-md) e [Cross-Repo Handoff Protocol](https://dev.to/gerodriguez/cross-repo-handoff-protocol-coordinating-ai-coding-agents-across-separate-repositories-43a3)
- Escrita com uma frase por linha: [Manubot](https://github.com/manubot/rootstock/blob/main/USAGE.md)
- Verificação automática e decisão final humana: [claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow) e [academic-research-skills](https://github.com/Imbad0202/academic-research-skills)
