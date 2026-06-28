import pandas as pd
import matplotlib.pyplot as plt

plt.style.use("ggplot")

# ==========================================================
# LEITURA DOS DADOS
# ==========================================================

dados = pd.read_csv("dados/IED_tratado.csv")

ied_por_ano = pd.read_csv("resultados/ied_por_ano.csv")

media_periodo = pd.read_csv("resultados/media_ied_por_periodo.csv")

top5 = pd.read_csv("resultados/top5_setores.csv")

quedas = pd.read_csv("resultados/top5_quedas_2019_2023.csv")

altas = pd.read_csv("resultados/top5_aumentos_2019_2023.csv")

altas2523 = pd.read_csv("resultados/top5_aumentos_2023_2025.csv")

# ==========================================================
# 1. EVOLUÇÃO DO IED TOTAL
# ==========================================================

plt.figure(figsize=(11,6))

plt.plot(
    ied_por_ano["Ano"],
    ied_por_ano["IED"],
    marker="o",
    linewidth=2
)

plt.title("Investimento Estrangeiro Direto Total no Brasil (2010–2025)", fontsize=14)

plt.xlabel("Ano")

plt.ylabel("IED (US$ milhões)")

plt.grid(True)

plt.tight_layout()

plt.savefig("graficos/01_ied_total.png", dpi=300)

plt.close()

# ==========================================================
# 2. MÉDIA DO IED POR PERÍODO
# ==========================================================

plt.figure(figsize=(8,6))

barras = plt.bar(
    media_periodo["Período"],
    media_periodo["Média IED"]
)

plt.title("Média anual do IED por período", fontsize=14)

plt.ylabel("Média anual (US$ milhões)")

for barra in barras:

    altura = barra.get_height()

    plt.text(
        barra.get_x()+barra.get_width()/2,
        altura,
        f"{altura:,.0f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig("graficos/02_media_periodos.png", dpi=300)

plt.close()

# ==========================================================
# 3. EVOLUÇÃO DOS 5 MAIORES SETORES
# ==========================================================

top5_lista = top5["Setor"].tolist()

dados_top5 = dados[dados["Setor"].isin(top5_lista)]

plt.figure(figsize=(12,7))

for setor in top5_lista:

    subset = dados_top5[dados_top5["Setor"] == setor]

    plt.plot(
        subset["Ano"],
        subset["IED"],
        marker="o",
        linewidth=2,
        label=setor
    )

plt.title("Evolução dos cinco setores com maior IED acumulado", fontsize=14)

plt.xlabel("Ano")

plt.ylabel("IED (US$ milhões)")

plt.legend(fontsize=8)

plt.grid(True)

plt.tight_layout()

plt.savefig("graficos/03_top5_evolucao.png", dpi=300)

plt.close()

# ==========================================================
# 4. RANKING DOS 5 MAIORES SETORES
# ==========================================================

plt.figure(figsize=(10,6))

plt.barh(
    top5["Setor"],
    top5["IED"]
)

plt.title("Cinco setores com maior IED acumulado (2010–2025)", fontsize=14)

plt.xlabel("IED acumulado (US$ milhões)")

plt.tight_layout()

plt.savefig("graficos/04_top5_setores.png", dpi=300)

plt.close()

# ==========================================================
# 5. MAIORES QUEDAS
# ==========================================================

plt.figure(figsize=(10,6))

plt.barh(
    quedas["Setor"],
    quedas["Variação"]
)

plt.title("Cinco maiores quedas do IED (2019–2023)", fontsize=14)

plt.xlabel("Variação do IED")

plt.tight_layout()

plt.savefig("graficos/05_quedas.png", dpi=300)

plt.close()

# ==========================================================
# 6. MAIORES AUMENTOS (2019-2023)
# ==========================================================

plt.figure(figsize=(10,6))

plt.barh(
    altas["Setor"],
    altas["Variação"]
)

plt.title("Cinco maiores aumentos do IED (2019–2023)", fontsize=14)

plt.xlabel("Variação do IED")

plt.tight_layout()

plt.savefig("graficos/06_altas_2019_2023.png", dpi=300)

plt.close()

# ==========================================================
# 7. MAIORES AUMENTOS (2023-2025)
# ==========================================================

plt.figure(figsize=(10,6))

plt.barh(
    altas2523["Setor"],
    altas2523["Variação"]
)

plt.title("Cinco maiores aumentos do IED (2023–2025)", fontsize=14)

plt.xlabel("Variação do IED")

plt.tight_layout()

plt.savefig("graficos/07_altas_2023_2025.png", dpi=300)

plt.close()

# ==========================================================
# FIM
# ==========================================================

print("="*60)
print("GRÁFICOS GERADOS COM SUCESSO")
print("="*60)

print()

print("Arquivos salvos na pasta graficos/:")
print()

print("01_ied_total.png")
print("02_media_periodos.png")
print("03_top5_evolucao.png")
print("04_top5_setores.png")
print("05_quedas.png")
print("06_altas_2019_2023.png")
print("07_altas_2023_2025.png")