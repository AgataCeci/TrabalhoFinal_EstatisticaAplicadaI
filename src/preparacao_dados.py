import pandas as pd

# ==========================================================
# PREPARAÇÃO DOS DADOS
# Projeto: Estatística Aplicada - Relações Internacionais
# ==========================================================

# ==========================================================
# 1. Ler a base limpa
# ==========================================================

dados = pd.read_csv("dados/IED_limpo.csv")

# ==========================================================
# 2. Transformar de formato wide para long
# ==========================================================

dados_long = dados.melt(
    id_vars="Setor",
    var_name="Ano",
    value_name="IED"
)

# ==========================================================
# 3. Converter tipos
# ==========================================================

dados_long["Ano"] = dados_long["Ano"].astype(int)
dados_long["IED"] = pd.to_numeric(dados_long["IED"], errors="coerce")

# ==========================================================
# 4. Criar a coluna "Período"
# ==========================================================

def classificar_periodo(ano):
    if ano <= 2019:
        return "Pré-pandemia"
    elif ano <= 2022:
        return "Pandemia"
    else:
        return "Pós-pandemia"

dados_long["Período"] = dados_long["Ano"].apply(classificar_periodo)

# ==========================================================
# 5. Reorganizar as colunas
# ==========================================================

dados_long = dados_long[
    ["Setor", "Ano", "Período", "IED"]
]

# ==========================================================
# 6. Ordenar os dados
# ==========================================================

dados_long = dados_long.sort_values(
    by=["Setor", "Ano"]
).reset_index(drop=True)

# ==========================================================
# 7. Salvar a nova base
# ==========================================================

dados_long.to_csv(
    "dados/IED_tratado.csv",
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# 8. Resumo
# ==========================================================

print("=" * 60)
print("PREPARAÇÃO DOS DADOS CONCLUÍDA")
print("=" * 60)

print(f"\nNúmero de registros: {len(dados_long)}")
print(f"Número de setores: {dados_long['Setor'].nunique()}")
print(f"Número de anos: {dados_long['Ano'].nunique()}")

print("\nPrimeiras linhas:")
print(dados_long.head())

print("\nÚltimas linhas:")
print(dados_long.tail())

print("\nPeríodos encontrados:")
print(dados_long["Período"].value_counts())

print("\nArquivo salvo em:")
print("dados/IED_tratado.csv")