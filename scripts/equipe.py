"""Coordena as tarefas do grupo. Só precisa de Python 3 e Git.

  python scripts/equipe.py listar            mostra as tarefas e quem está com cada uma
  python scripts/equipe.py pegar 002 Ana     reserva a tarefa 002 para Ana
  python scripts/equipe.py verificar         confere citações, fontes e tarefas
  python scripts/equipe.py pronta 002        diz se a tarefa pode ir para a main (usado pelo GitHub)
"""
import os
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CAMPOS = ("titulo", "situacao", "responsavel", "revisor", "depende", "arquivos")


def git(*args, ok=False):
    r = subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=RAIZ,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode and not ok:
        sys.exit(f"Erro no git {args[0]}:\n{r.stderr.strip()}")
    return r


def ler_tarefa(nome, texto):
    t = {"id": Path(nome).name[:3], "caminho": nome}
    cabecalho = re.match(r"---\r?\n(.*?)\r?\n---", texto, re.S)
    for linha in (cabecalho.group(1) if cabecalho else "").splitlines():
        campo, sep, valor = linha.partition(":")
        if sep:
            t[campo.strip()] = valor.strip()
    for campo in ("depende", "arquivos"):
        t[campo + "_lista"] = [v.strip() for v in t.get(campo, "").split(",") if v.strip()]
    return t


def tarefas_da_main():
    nomes = git("ls-tree", "--name-only", "origin/main", "tarefas/").stdout.splitlines()
    return [ler_tarefa(n, git("show", f"origin/main:{n}").stdout)
            for n in nomes if re.match(r"tarefas/\d{3}-.*\.md$", n)]


def reservas():
    """Branches tarefa/NNN no GitHub: {id: responsável}."""
    saida = git("for-each-ref", "--format=%(refname:short)", "refs/remotes/origin/tarefa/").stdout
    achadas = {}
    for ref in saida.split():
        num = ref.rsplit("/", 1)[1]
        nomes = git("ls-tree", "--name-only", ref, "tarefas/").stdout.splitlines()
        nome = next((n for n in nomes if n.startswith(f"tarefas/{num}-")), None)
        t = ler_tarefa(nome, git("show", f"{ref}:{nome}").stdout) if nome else {}
        achadas[num] = t.get("responsavel") or "?"
    return achadas


def estado(t, concluidas, pegas):
    if t["id"] in concluidas:
        return "concluída"
    if t["id"] in pegas:
        return f"com {pegas[t['id']]}"
    faltam = [d for d in t["depende_lista"] if d not in concluidas]
    return "espera " + ", ".join(faltam) if faltam else "LIVRE"


def situacao_atual():
    git("fetch", "--prune", "--quiet", "origin")
    tarefas = tarefas_da_main()
    return tarefas, {t["id"] for t in tarefas if t.get("situacao") == "concluida"}, reservas()


def listar():
    tarefas, concluidas, pegas = situacao_atual()
    for t in tarefas:
        print(f"{t['id']}  {estado(t, concluidas, pegas):<18} {t.get('titulo', '')}")
    if not tarefas:
        print("Nenhuma tarefa na main.")


def pegar(num, pessoa):
    if git("status", "--porcelain").stdout.strip():
        sys.exit("Há alterações sem commit. Resolva-as antes de pegar uma tarefa.")
    tarefas, concluidas, pegas = situacao_atual()
    t = next((t for t in tarefas if t["id"] == num), None)
    if not t:
        sys.exit(f"A tarefa {num} não existe na main do GitHub.")
    e = estado(t, concluidas, pegas)
    if e != "LIVRE":
        sys.exit(f"Não é possível pegar a tarefa {num}: {e}.")
    branch, antes = f"tarefa/{num}", git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    git("switch", "--no-track", "-c", branch, "origin/main")
    arquivo = RAIZ / t["caminho"]
    texto = arquivo.read_text(encoding="utf-8")
    texto = re.sub(r"(?m)^responsavel:.*$", lambda _: f"responsavel: {pessoa}", texto, count=1)
    arquivo.write_text(texto, encoding="utf-8", newline="\n")
    git("add", t["caminho"])
    # O commit garante que dois pedidos simultâneos divirjam e o GitHub recuse o segundo.
    git("commit", "--quiet", "--allow-empty", "-m", f"Tarefa {num}: reservada por {pessoa}")
    envio = git("push", "--quiet", "-u", "origin", branch, ok=True)
    if envio.returncode:
        git("switch", "--quiet", antes)
        git("branch", "-D", branch)
        sys.exit("A reserva não foi feita: outra pessoa pode ter pegado a tarefa agora, ou o envio "
                 f"falhou. Rode 'listar' para conferir.\n{envio.stderr.strip()}")
    print(f"Tarefa {num} reservada para {pessoa}. Você está no branch {branch}.")
    print(f"Leia {t['caminho']} e edite somente: {t.get('arquivos', '')}")


def pronta(num):
    """Aprova a integração se a tarefa está concluída e só mexeu no que podia."""
    original = next((t for t in tarefas_da_main() if t["id"] == num), None)
    if not original:
        sys.exit(f"A tarefa {num} não existe na main.")
    caminho = original["caminho"]
    if not (RAIZ / caminho).exists():
        sys.exit(f"{caminho} foi apagado ou renomeado neste branch.")
    atual = ler_tarefa(caminho, (RAIZ / caminho).read_text(encoding="utf-8"))
    saida = {"pronta": "nao"}
    if atual.get("situacao") == "concluida":
        # Os limites vêm da main, para o próprio branch não poder ampliá-los.
        permitidos = [a.rstrip("/") for a in original["arquivos_lista"]] + [caminho, "referencias"]
        mudados = git("diff", "--name-only", "--no-renames", "origin/main...HEAD").stdout.splitlines()
        fora = [m for m in mudados if not any(m == p or m.startswith(p + "/") for p in permitidos)]
        if fora:
            sys.exit(f"A tarefa {num} alterou arquivos que não são dela:\n  " + "\n  ".join(fora))
        saida = {"pronta": "sim", "arquivo": caminho,
                 "titulo": f"Tarefa {num}: {atual.get('titulo', '')}"}
    print("Pronta para integrar." if saida["pronta"] == "sim" else "Ainda aberta: nada a integrar.")
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.writelines(f"{k}={v}\n" for k, v in saida.items())


def verificar():
    erros, avisos = [], []
    fich = RAIZ / "referencias" / "fichamentos"
    bib = (RAIZ / "referencias" / "referencias.bib").read_text(encoding="utf-8")
    chaves = re.findall(r"(?m)^\s*@\w+\s*\{\s*([^,\s]+)\s*,", bib)
    for c in sorted({c for c in chaves if chaves.count(c) > 1}):
        erros.append(f"referencias.bib: chave repetida: {c}")

    citadas = {}
    for p in sorted((RAIZ / "texto").glob("*.md")):
        texto = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"),
                       p.read_text(encoding="utf-8"), flags=re.S)
        for n, linha in enumerate(texto.splitlines(), 1):
            for c in re.findall(r"(?<![\w.])@(\w[\w:-]*)", linha):
                citadas.setdefault(c, f"texto/{p.name}:{n}")
            for m in re.findall(r"\[(?:FONTE\?|VERIFICAR)[^\]]*\]", linha):
                avisos.append(f"texto/{p.name}:{n}: pendência {m}")
    for c, onde in sorted(citadas.items()):
        if c not in chaves:
            erros.append(f"{onde}: @{c} não está em referencias.bib")
        f = fich / f"{c}.md"
        if not f.exists():
            erros.append(f"{onde}: @{c} não tem fichamento")
            continue
        m = re.search(r"Conferido na fonte original por:\*\*[ \t]*(.*)", f.read_text(encoding="utf-8"))
        if not m or not m.group(1).strip() or m.group(1).startswith("["):
            avisos.append(f"{onde}: @{c} ainda não foi conferida por uma pessoa")

    tarefas = []
    for p in sorted((RAIZ / "tarefas").glob("*.md")):
        if p.name in ("README.md", "_modelo.md"):
            continue
        if not re.match(r"\d{3}-", p.name):
            erros.append(f"tarefas/{p.name}: o nome deve começar com três dígitos e hífen")
            continue
        t = ler_tarefa(f"tarefas/{p.name}", p.read_text(encoding="utf-8"))
        tarefas.append(t)
        for campo in CAMPOS:
            if campo not in t:
                erros.append(f"{t['caminho']}: falta o campo '{campo}'")
        if t.get("situacao") not in ("aberta", "concluida"):
            erros.append(f"{t['caminho']}: situacao deve ser 'aberta' ou 'concluida'")
    ids = [t["id"] for t in tarefas]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        erros.append(f"tarefas: número {i} repetido")
    for t in tarefas:
        for d in t["depende_lista"]:
            if d not in ids:
                erros.append(f"{t['caminho']}: depende da tarefa {d}, que não existe")
    abertas = [t for t in tarefas if t.get("situacao") == "aberta"]
    for i, a in enumerate(abertas):
        for b in abertas[i + 1:]:
            comuns = set(a["arquivos_lista"]) & set(b["arquivos_lista"])
            if comuns and a["id"] not in b["depende_lista"] and b["id"] not in a["depende_lista"]:
                avisos.append(f"tarefas {a['id']} e {b['id']} editam {', '.join(sorted(comuns))}: "
                              "risco de conflito; faça uma depender da outra")

    for a in avisos:
        print("AVISO", a)
    for e in erros:
        print("ERRO ", e)
    print(f"{len(erros)} erro(s), {len(avisos)} aviso(s).")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    match sys.argv[1:]:
        case ["listar"]:
            listar()
        case ["pegar", num, pessoa] if re.fullmatch(r"\d{3}", num):
            pegar(num, pessoa)
        case ["pronta", num] if re.fullmatch(r"\d{3}", num):
            pronta(num)
        case ["verificar"]:
            verificar()
        case _:
            sys.exit(__doc__)
