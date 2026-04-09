import polars as pl

df_completo = pl.scan_csv('violencia_domestica.csv', ignore_errors=True, infer_schema_length=10000)

traducao_local = {
    "01": "Residência",
    "02": "Habitação Coletiva",
    "03": "Escola",
    "04": "Local de Prática Esportiva",
    "05": "Bar ou similar",
    "06": "Via Pública",
    "07": "Comércio/Serviços",
    "08": "Indústria/Construção",
    "09": "Outros",
    "99": "Ignorado"
}

df_analise = (
    df_completo
    .filter(pl.col("__UFRES").str.strip_chars() == "CE")
    .with_columns([
        pl.col("LOCAL_OCOR").replace_strict(traducao_local, default="Não Informado").alias("LOCAL_NOME")
    ])
)

resultado_ce = (
    df_analise
    .group_by("LOCAL_NOME")
    .agg(pl.len().alias("contagem"))
    .with_columns(
        (pl.col("contagem") / pl.col("contagem").sum() * 100).round(2).alias("percentual (%)")
    )
    .sort("contagem", descending=True)
    .collect()
)

print("--- Análise Descritiva: Locais de Ocorrência no Ceará ---")
print(resultado_ce)

total_ce = resultado_ce["contagem"].sum()
print(f"\nTotal de registros filtrados (CE): {total_ce:,}")