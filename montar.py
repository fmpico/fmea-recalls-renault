"""Gera o index.html a partir de modelo.html (página) e casos.json (dados).

Uso: python montar.py
Edite casos.json para corrigir ou acrescentar um recall e rode de novo.
"""
import json
from datetime import date
from pathlib import Path
from statistics import median

RAIZ = Path(__file__).resolve().parent


def ocorrencia(dias):
    """Nota estimada pelo tempo de produção afetada."""
    return 3 if dias <= 14 else 5 if dias <= 92 else 6 if dias <= 365 else 7


casos = json.loads((RAIZ / "casos.json").read_text(encoding="utf-8"))
for c in casos:
    de, ate, aviso = (date.fromisoformat(c[k]) for k in ("de", "ate", "aviso"))
    if not de <= ate <= aviso:
        raise SystemExit(f"Datas fora de ordem em {c['id']}")
    c["p"] = (ate - de).days + 1  # dias de produção com carros afetados
    c["t"] = (aviso - de).days  # do primeiro carro afetado até a convocação
    c["O"] = ocorrencia(c["p"])
    c["jo"] = (f"Os carros afetados saíram ao longo de {c['p']} dias de produção. Quanto mais "
               "longo o período, mais a causa se repetiu sem ser corrigida.")
    print(f"{c['id']:8} {c['t']:5} dias   NPR {c['S'] * c['O'] * c['D']}")
print("Mediana:", median(c["t"] for c in casos), "dias")

dados = json.dumps(casos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
pagina = (RAIZ / "modelo.html").read_text(encoding="utf-8").replace("/*CASOS*/", dados)
(RAIZ / "index.html").write_text(pagina, encoding="utf-8", newline="\n")
print("index.html atualizado")
