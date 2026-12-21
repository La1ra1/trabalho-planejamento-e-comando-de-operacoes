# Estudo de Caso 01: incêndio em comércio com moradia nos fundos

Trabalho da disciplina de Planejamento e Comando de Operações Bombeiro Militar, para apresentação à plenária. Os integrantes editam este repositório com agentes de IA.

**Equipe:** cadetes Prata, Israel, Danilo, Brescovit, Feio, Wilner e Lauro.

O enunciado completo e a divisão das partes estão no [PLANO.md](PLANO.md).

## Onde fica cada coisa

| Caminho | Conteúdo |
|---|---|
| [PLANO.md](PLANO.md) | Enunciado, divisão das partes, termos e decisões do grupo |
| [AGENTS.md](AGENTS.md) | Regras que todos os agentes de IA seguem |
| [tarefas/](tarefas/README.md) | O que há para fazer, quem está fazendo e as notas de passagem |
| `scripts/equipe.py` | Lista e reserva tarefas; confere citações |
| `texto/` | O trabalho, um arquivo por parte |
| `referencias/referencias.bib` | Todas as fontes citadas |
| `referencias/fichamentos/` | Um fichamento por fonte lida |
| `referencias/pdfs/` | PDFs das fontes; ficam só no seu computador |
| `dados/` | Dados de apoio, se houver |
| `figuras/` | Imagens e gráficos usados no texto |

## Como trabalhar

O trabalho é dividido em tarefas pequenas, na pasta [tarefas/](tarefas/README.md). Você pode rodar os comandos ou pedir ao seu agente, por exemplo: "pegue a tarefa 003 para mim".

1. Veja o que está livre e reserve uma tarefa (precisa de Python 3.10 ou mais novo):

   ```
   python scripts/equipe.py listar
   python scripts/equipe.py pegar 003 Ana
   ```

2. Trabalhe com seu agente. Abra-o na raiz do repositório, para que ele leia as regras. Ao retomar uma tarefa em outro dia, atualize antes com `git pull` e `git merge origin/main`; o agente também é instruído a fazer isso.
3. Leia tudo o que o agente escreveu e confira cada citação na fonte original.
4. Quando o texto estiver aprovado por você e pelo revisor, preencha a **Passagem** no arquivo da tarefa, mude para `situacao: concluida` e rode `python scripts/equipe.py verificar`.
5. Faça commit e envie com `git push`. O GitHub abre o pull request, verifica, faz o merge na `main` e apaga o branch. Se algo falhar, o motivo aparece na aba *Actions*.

Ninguém escreve direto na `main`, e cada branch é de uma pessoa e do agente dela.

## Agentes de IA

As regras ficam somente no `AGENTS.md`. O Codex, o Cursor e o GitHub Copilot leem esse arquivo; o Claude Code e o Gemini CLI chegam a ele por meio de `CLAUDE.md` e `GEMINI.md`. Se usar uma IA no navegador, como o ChatGPT, cole o conteúdo do `AGENTS.md` e do `PLANO.md` no início da conversa.
