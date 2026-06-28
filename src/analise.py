import pandas as pd

# ==========================================================
# ANÁLISE DOS DADOS
# Projeto: Estatística Aplicada - Relações Internacionais
# ==========================================================

# ==========================================================
# 1. Ler a base tratada
# ==========================================================

dados = pd.read_csv("dados/IED_tratado.csv")

# ==========================================================
# 2. Separar o TOTAL dos setores
# ==========================================================

total = dados[dados["Setor"] == "TOTAL"].copy()

setores = dados[dados["Setor"] != "TOTAL"].copy()

# ==========================================================
# 3. IED TOTAL POR ANO
# ==========================================================

ied_por_ano = total[["Ano", "IED"]]

ied_por_ano.to_csv(
    "resultados/ied_por_ano.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# 4. MÉDIA ANUAL DO IED POR PERÍODO
# ==========================================================

ied_por_periodo = (
    total.groupby("Período")["IED"]
    .mean()
    .reset_index()
)

ordem = ["Pré-pandemia", "Pandemia", "Pós-pandemia"]

ied_por_periodo["Período"] = pd.Categorical(
    ied_por_periodo["Período"],
    categories=ordem,
    ordered=True
)

ied_por_periodo = ied_por_periodo.sort_values("Período")

ied_por_periodo.rename(
    columns={"IED": "Média IED"},
    inplace=True
)

ied_por_periodo.to_csv(
    "resultados/media_ied_por_periodo.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# 5. TOP 5 SETORES COM MAIOR IED ACUMULADO
# ==========================================================

top5_setores = (
    setores.groupby("Setor")["IED"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)

top5_setores.to_csv(
    "resultados/top5_setores.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# 6. MAIORES VARIAÇÕES 2019 -> 2023
# ==========================================================

dados_2019 = setores[setores["Ano"] == 2019][["Setor", "IED"]]
dados_2023 = setores[setores["Ano"] == 2023][["Setor", "IED"]]

comparacao_2019_2023 = dados_2019.merge(
    dados_2023,
    on="Setor",
    suffixes=("_2019", "_2023")
)

comparacao_2019_2023["Variação"] = (
    comparacao_2019_2023["IED_2023"]
    - comparacao_2019_2023["IED_2019"]
)

# Top 5 aumentos

top5_aumentos_2019_2023 = (
    comparacao_2019_2023
    .sort_values("Variação", ascending=False)
    .head(5)
)

top5_aumentos_2019_2023.to_csv(
    "resultados/top5_aumentos_2019_2023.csv",
    index=False,
    encoding="utf-8-sig"
)

# Top 5 quedas

top5_quedas_2019_2023 = (
    comparacao_2019_2023
    .sort_values("Variação")
    .head(5)
)

top5_quedas_2019_2023.to_csv(
    "resultados/top5_quedas_2019_2023.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# 7. MAIORES VARIAÇÕES 2023 -> 2025
# ==========================================================

dados_2025 = setores[setores["Ano"] == 2025][["Setor", "IED"]]

comparacao_2023_2025 = dados_2023.merge(
    dados_2025,
    on="Setor",
    suffixes=("_2023", "_2025")
)

comparacao_2023_2025["Variação"] = (
    comparacao_2023_2025["IED_2025"]
    - comparacao_2023_2025["IED_2023"]
)

top5_aumentos_2023_2025 = (
    comparacao_2023_2025
    .sort_values("Variação", ascending=False)
    .head(5)
)

top5_aumentos_2023_2025.to_csv(
    "resultados/top5_aumentos_2023_2025.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# 8. RESUMO
# ==========================================================

print("=" * 60)
print("ANÁLISE CONCLUÍDA")
print("=" * 60)

print("\nArquivos gerados:")

arquivos = [
    "ied_por_ano.csv",
    "media_ied_por_periodo.csv",
    "top5_setores.csv",
    "top5_aumentos_2019_2023.csv",
    "top5_quedas_2019_2023.csv",
    "top5_aumentos_2023_2025.csv"
]

for arquivo in arquivos:
    print(f"✓ resultados/{arquivo}")