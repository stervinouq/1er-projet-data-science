"""
Module pour le prétraitement des données
"""

def load_data(filepath):
    """Charge les données depuis un fichier CSV"""
    import pandas as pd
    return pd.read_csv(filepath)

def clean_data(df):
    """Nettoie les données"""
    return df.dropna()

if __name__ == "__main__":
    print("Module de prétraitement chargé!")
