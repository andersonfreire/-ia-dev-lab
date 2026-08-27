import pandas as pd


def limpar_dados_cadastrais(df: pd.DataFrame) -> pd.DataFrame:
    df_limpo = df.dropna()
    df_limpo = df_limpo.assign(email=df_limpo["email"].str.lower())
    return df_limpo
