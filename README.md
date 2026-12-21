# [TÍTULO DO TRABALHO]

Trabalho acadêmico escrito por três pessoas, cada uma com seu agente de IA.

| Integrante | Usuário no GitHub | Seções |
|---|---|---|
| [Pessoa A] | [usuário] | ver [PLANO.md](PLANO.md) |
| [Pessoa B] | [usuário] | ver [PLANO.md](PLANO.md) |
| [Pessoa C] | [usuário] | ver [PLANO.md](PLANO.md) |

## Onde fica cada coisa

| Caminho | Conteúdo |
|---|---|
| [PLANO.md](PLANO.md) | Tema, objetivos, responsáveis, prazos e decisões do grupo |
| [AGENTS.md](AGENTS.md) | Regras que todos os agentes de IA seguem |
| `texto/` | O trabalho, um arquivo por seção |
| `referencias/referencias.bib` | Todas as fontes citadas |
| `referencias/fichamentos/` | Um fichamento por fonte lida |
| `referencias/pdfs/` | PDFs das fontes; ficam só no seu computador |
| `dados/` | Dados da pesquisa |
| `figuras/` | Imagens e gráficos usados no texto |

## Como trabalhar

1. Confira no [PLANO.md](PLANO.md) qual seção é sua.
2. Atualize sua cópia e crie um branch para a tarefa:

   ```
   git switch main
   git pull
   git switch -c ana/introducao-contexto
   ```

3. Trabalhe com seu agente. Abra-o na raiz do repositório, para que ele leia as regras.
4. Leia tudo o que o agente escreveu e confira cada citação na fonte original.
5. Envie e abra um pull request no GitHub:

   ```
   git add texto/01-introducao.md
   git commit -m "Introdução: contextualiza o problema"
   git push -u origin ana/introducao-contexto
   ```

6. Outra pessoa do grupo revisa e aprova. Só então o branch entra na `main`.

### Branches

- `main` guarda só texto revisado. Ninguém escreve direto nela.
- Cada tarefa tem um branch, com o nome `pessoa/secao-tarefa`: `ana/introducao-contexto`, `bruno/metodologia-coleta`.
- Cada branch é de uma pessoa e do agente dela. Dois agentes não trabalham no mesmo branch.
- O branch dura poucos dias. Depois do merge, apague-o e crie outro a partir da `main` atualizada.
- Mudanças no `PLANO.md` vão em um pull request próprio, para chegarem logo aos outros agentes.

Prefira pull requests pequenos: são mais fáceis de revisar e geram menos conflitos.

## Agentes de IA

As regras ficam somente no `AGENTS.md`. O Codex, o Cursor e o GitHub Copilot leem esse arquivo; o Claude Code e o Gemini CLI chegam a ele por meio de `CLAUDE.md` e `GEMINI.md`. Se usar uma IA no navegador, como o ChatGPT, cole o conteúdo do `AGENTS.md` e do `PLANO.md` no início da conversa.
