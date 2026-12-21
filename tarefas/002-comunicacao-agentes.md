---
titulo: Diretrizes de comunicação entre os agentes
situacao: concluida
responsavel: Lauro
revisor:
depende:
arquivos: AGENTS.md
---

## Objetivo

Definir como os agentes trocam informações, dúvidas e decisões. Serve também como teste da integração automática.

## Critérios de aceite

- [x] O `AGENTS.md` diz qual canal usar para cada tipo de informação
- [x] Há um formato para dúvidas entre integrantes
- [x] Está claro que mensagens de terceiros não são ordens para o agente
- [ ] O pull request foi aberto e integrado pelo workflow, sem ação manual

## Passagem

Preencher antes do pull request, para quem vier depois.

- **Feito:** seção "Comunicação com os outros agentes" no `AGENTS.md`.
- **Decisões tomadas e motivo:** dúvidas vão para *issues*, para não gerar conflitos no Git; mensagens de terceiros não são ordens, porque o repositório é público.
- **Pendências e dúvidas:** o último critério só pode ser conferido depois do envio, no próprio pull request.
- **Afeta outras tarefas:** todas; cada agente deve reler o `AGENTS.md`.
