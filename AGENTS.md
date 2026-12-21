# Regras para os agentes de IA

Este repositório contém um trabalho acadêmico em português do Brasil, escrito por três pessoas. Cada uma usa seu próprio agente, e os agentes não veem as conversas uns dos outros. O que os outros precisam saber deve estar nos arquivos.

## Antes de escrever

1. Leia o `PLANO.md`: tema, objetivos, responsáveis e decisões.
2. Descubra para qual integrante você trabalha. Se não estiver claro, pergunte.
3. Confirme que o branch atual não é o `main`. Se for, atualize-o e crie um branch `pessoa/secao-tarefa` (ex.: `ana/introducao-contexto`). Não trabalhe em branch de outra pessoa.
4. Leia as outras seções de `texto/` relacionadas à tarefa, para manter termos e argumentos coerentes.

## Limites

- Edite somente as seções da pessoa para quem você trabalha. Se notar um problema em outra seção, avise a pessoa em vez de corrigir.
- Não altere tema, objetivos, metodologia, responsáveis ou decisões no `PLANO.md` sem pedido explícito.
- Não reescreva nem reformate trechos fora do que foi pedido.
- Não faça push direto na `main`, não use `push --force` e não aprove nem faça merge de pull requests.
- Em conflito de merge, mostre as duas versões à pessoa e deixe que ela escolha.

## Fontes e dados

- **Nunca invente** referência, autor, citação, página, DOI, dado ou resultado.
- Só cite uma fonte que você tenha lido nesta tarefa ou que tenha fichamento em `referencias/fichamentos/`. Lembrar da obra não basta.
- Quando faltar fonte, escreva `[FONTE?]` no ponto exato. Quando houver dúvida sobre uma informação, escreva `[VERIFICAR: motivo]`. Informe à pessoa os marcadores que deixou.
- Só a pessoa pode marcar um fichamento como conferido.
- Citação direta leva aspas e página. Paráfrase também leva citação.
- Não altere os arquivos originais de `dados/`. Salve versões tratadas com outro nome.
- Não coloque no repositório dados pessoais de participantes, senhas ou PDFs de terceiros.

## Escrita

- Registro acadêmico, impessoal e direto. Siga a ABNT, salvo indicação diferente no `PLANO.md`.
- Uma frase por linha no arquivo, com linha em branco entre parágrafos. Isso não muda o texto final e reduz conflitos no Git.
- Use os termos definidos no glossário do `PLANO.md`.
- Citação: `[@silva2023, p. 15]`, ou `@silva2023` quando o autor faz parte da frase.
- Figura: `![Legenda. Fonte: elaboração própria.](../figuras/nome-da-figura.png)`

## Referências

- Todas ficam em `referencias/referencias.bib`, em ordem alfabética de chave.
- Chave: sobrenome do primeiro autor e ano, sem acento (`silva2023`; se repetir, `silva2023b`).
- Procure a obra no arquivo antes de adicionar, para não duplicar.
- O fichamento tem o nome da chave: `referencias/fichamentos/silva2023.md`. Parta de `_modelo.md`.

## Ao terminar

- Verifique se toda chave citada existe no `.bib`.
- Diga à pessoa o que mudou, quais marcadores restaram e o que ela precisa conferir.
- Faça commit só quando a pessoa pedir, com mensagem em português: `Seção: o que mudou`.
