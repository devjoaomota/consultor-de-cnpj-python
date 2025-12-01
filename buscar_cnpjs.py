import requests
import pandas as pd
import re
import time

INPUT_TXT = "cnpjs.txt"
OUTPUT_CSV = "resultado_cnpjs.csv"
SLEEP_BETWEEN = 0.4

def limpar_cnpj(cnpj):
    """Remove caracteres não numéricos e completa com zeros se necessário."""
    if not cnpj:
        return ""
    return re.sub(r"\D", "", str(cnpj)).zfill(14)

def get_brasilapi(cnpj):
    url = f"https://brasilapi.com.br/api/cnpj/v1/{cnpj}"
    r = requests.get(url, timeout=10)
    if r.status_code == 200:
        data = r.json()
        return data.get("razao_social") or data.get("nome_fantasia"), "BrasilAPI", "ok"
    return None, "BrasilAPI", f"erro_{r.status_code}"

def get_receitaws(cnpj):
    url = f"https://receitaws.com.br/v1/cnpj/{cnpj}"
    r = requests.get(url, timeout=15)
    if r.status_code == 200:
        data = r.json()
        nome = data.get("nome") or data.get("razao_social")
        if nome:
            return nome, "ReceitaWS", "ok"
    return None, "ReceitaWS", f"erro_{r.status_code}"

def get_cnpjws(cnpj):
    url = f"https://publica.cnpj.ws/cnpj/{cnpj}"
    r = requests.get(url, timeout=15)
    if r.status_code == 200:
        data = r.json()
        nome = data.get("razao_social") or data.get("nome_fantasia")
        if nome:
            return nome, "CNPJ.ws", "ok"
    return None, "CNPJ.ws", f"erro_{r.status_code}"

def buscar_nome(cnpj):
    """Consulta em múltiplas APIs até encontrar"""
    for func in [get_brasilapi, get_receitaws, get_cnpjws]:
        try:
            nome, fonte, status = func(cnpj)
            if nome:
                return nome, fonte, status
        except Exception as e:
            fonte = func.__name__
            status = f"erro_{str(e)}"
        time.sleep(0.3)
    return "", "nenhuma", "nao_encontrado"

def main():
    with open(INPUT_TXT, "r", encoding="utf-8") as f:
        linhas = [limpar_cnpj(l.strip()) for l in f if l.strip()]

    resultados = []
    print(f"Iniciando busca de {len(linhas)} CNPJs...")

    for i, cnpj in enumerate(linhas, 1):
        nome, fonte, status = buscar_nome(cnpj)
        resultados.append({"cnpj": cnpj, "razao_social": nome, "fonte": fonte, "status": status})
        print(f"[{i}/{len(linhas)}] {cnpj} → {nome or 'não encontrado'} ({fonte})")
        time.sleep(SLEEP_BETWEEN)

    df = pd.DataFrame(resultados)
    df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")
    print("\n✅ Consulta finalizada!")
    print(f"Arquivo salvo em: {OUTPUT_CSV}")

if __name__ == "__main__":
    main()