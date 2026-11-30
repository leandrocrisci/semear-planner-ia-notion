#!/usr/bin/env python3
"""Cria milestones, labels e issues do Semear no GitHub, a partir de issues.csv.

Requisitos: GitHub CLI (gh) instalada e autenticada (gh auth login) e Python 3.

Uso:
  python scripts/criar_issues.py --repo USUARIO/REPOSITORIO              # simulação
  python scripts/criar_issues.py --repo USUARIO/REPOSITORIO --executar   # cria de verdade

Rode a execução UMA vez: o script não verifica se uma issue já existe.
"""
import argparse, csv, datetime, shlex, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARQ_ISSUES = RAIZ / 'issues.csv'

# Fim de cada sprint (milestone). Fonte: cronograma Scrum do projeto.
SPRINTS = {
    'S01 - Descoberta e fundação': '2026-10-04',
    'S02 - API e dados': '2026-10-10',
    'S03 - Interface e cadastros': '2026-10-16',
    'S04 - Avaliações e indicadores': '2026-10-21',
    'S05 - Suprimentos e segurança': '2026-10-25',
    'S06 - Validação e entrega': '2026-10-28',
}
COR_TIPO = '1F4E79'
COR_COMPONENTE = '5B2A86'


def executa(cmd, executar, tolera_erro=False):
    """Mostra o comando. Se executar=True, roda e devolve a saída."""
    print('$', ' '.join(shlex.quote(c) for c in cmd))
    if not executar:
        return ''
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        msg = (r.stderr or r.stdout).strip()
        if tolera_erro:
            print('  (ignorado)', msg.splitlines()[0] if msg else '')
            return ''
        sys.exit(f'Erro ao executar o comando: {msg}')
    return r.stdout.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--repo', required=True, help='USUARIO/REPOSITORIO')
    ap.add_argument('--executar', action='store_true', help='cria de verdade (sem isso, só simula)')
    a = ap.parse_args()

    with open(ARQ_ISSUES, newline='', encoding='utf-8') as f:
        issues = list(csv.DictReader(f))

    print(f"Modo: {'EXECUÇÃO' if a.executar else 'SIMULAÇÃO (nada será criado)'} | Repositório: {a.repo}\n")

    print('== Milestones ==')
    for nome, fim in SPRINTS.items():
        executa(['gh', 'api', f'repos/{a.repo}/milestones', '--method', 'POST',
                 '-f', f'title={nome}', '-f', 'state=open',
                 '-f', f'due_on={fim}T23:59:59Z',
                 '-f', f'description=Sprint do projeto Semear, com fim em {fim}.'],
                a.executar, tolera_erro=True)

    print('\n== Labels ==')
    rotulos = {}
    for i in issues:
        for r in i['rotulos'].split(';'):
            r = r.strip()
            if r:
                rotulos[r] = COR_TIPO if r.startswith('tipo:') else COR_COMPONENTE
    for nome, cor in sorted(rotulos.items()):
        executa(['gh', 'label', 'create', nome, '--repo', a.repo, '--color', cor, '--force'],
                a.executar, tolera_erro=True)

    print('\n== Issues ==')
    for i in issues:
        cmd = ['gh', 'issue', 'create', '--repo', a.repo, '--title', i['titulo'], '--body', i['corpo'],
               '--label', ','.join(r.strip() for r in i['rotulos'].split(';') if r.strip()),
               '--milestone', i['marco']]
        url = executa(cmd, a.executar)
        if i['estado'] == 'fechada':
            alvo = url if (a.executar and url) else '<URL-DA-ISSUE>'
            executa(['gh', 'issue', 'close', alvo, '--repo', a.repo, '--reason', 'completed'], a.executar)

    print('\nConcluído.' if a.executar else '\nSimulação concluída. Confira os comandos e rode de novo com --executar.')


if __name__ == '__main__':
    main()
