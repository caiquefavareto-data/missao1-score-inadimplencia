"""Teste rápido do ambiente para a Missão 1 (Python + pandas).

Rode com:  python checar_ambiente.py
Não instala nada e não muda nada no computador — só confere e avisa.
"""

import sys

print(f"Python: {sys.version.split()[0]}")

try:
    import pandas as pd
except ModuleNotFoundError:
    print("pandas: NÃO encontrado")
    print()
    print("Para instalar, rode este comando no terminal:")
    print(f'  "{sys.executable}" -m pip install pandas')
    print()
    print("Depois rode este teste de novo. Se travar, manda o erro para o Smarteacher.")
else:
    print(f"pandas: OK (versão {pd.__version__})")
    print()
    print("Tudo pronto para a Missão 1. 🎯")
    print("Às 21h, depois do inglês, a gente abre o notebook missao1_inicio.ipynb")
    print("com o carteira-credito-ficticia.csv na mesma pasta.")
