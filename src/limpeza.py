import pandas as pd

# ==========================================================
# LIMPEZA DA BASE DE IED DO BANCO CENTRAL
# Projeto: Estatística Aplicada - Relações Internacionais
# ==========================================================

# Caminho da planilha original
arquivo = "dados/IDP_matriz_pais_vs_setor_p.xlsx"

# ==========================================================
# 1. Ler a planilha sem cabeçalho
# ==========================================================

df = pd.read_excel(arquivo, header=None)

# ==========================================================
# 2. Criar os nomes das colunas (2010 a 2025)
# ==========================================================

anos = [str(int(ano)) for ano in df.iloc[5, 1:17]]
colunas = ["Setor"] + anos

# ==========================================================
# 3. Selecionar apenas:
#    - Nome do setor
#    - Colunas de 2010 a 2025
# ==========================================================

dados = df.iloc[8:, 0:17].copy()
dados.columns = colunas

# ==========================================================
# 4. Remover linhas totalmente vazias
# ==========================================================

dados = dados.dropna(how="all")

# ==========================================================
# 5. Remover linhas sem nome de setor
# ==========================================================

dados = dados[dados["Setor"].notna()]

# ==========================================================
# 6. Remover notas de rodapé
# ==========================================================

dados = dados[
    ~dados["Setor"].astype(str).str.match(r"^[12]/")
]

# ==========================================================
# 7. Substituir "-" por valores ausentes
# ==========================================================

dados = dados.replace("-", pd.NA)

# ==========================================================
# 8. Converter todas as colunas de anos para números
# ==========================================================

for coluna in anos:
    dados[coluna] = pd.to_numeric(dados[coluna], errors="coerce")

# ==========================================================
# 9. Resetar o índice
# ==========================================================

dados = dados.reset_index(drop=True)

# ==========================================================
# 10. Salvar a base limpa
# ==========================================================

dados.to_csv("dados/IED_limpo.csv", index=False, encoding="utf-8-sig")

# Se preferir salvar também em Excel, descomente:
# dados.to_excel("dados/IED_limpo.xlsx", index=False)

# ==========================================================
# 11. Resumo da limpeza
# ==========================================================

print("=" * 60)
print("LIMPEZA CONCLUÍDA")
print("=" * 60)

print(f"\nNúmero de setores: {dados.shape[0]}")
print(f"Número de anos: {len(anos)}")

print("\nPrimeiras linhas:")
print(dados.head())

print("\nÚltimas linhas:")
print(dados.tail())

print("\nArquivo salvo em:")
print("dados/IED_limpo.csv")