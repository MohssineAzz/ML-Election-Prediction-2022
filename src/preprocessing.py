import pandas as pd
from sklearn.preprocessing import StandardScaler

def preprocess_data(df, target_column=None, drop_cols=None, normalize=True):
    """
    Nettoie et prépare les données pour le machine learning.
    
    - target_column : nom de la colonne cible (% Voix/Ins)
    - drop_cols : liste de colonnes à supprimer (non utiles ou non numériques)
    - normalize : si True, applique StandardScaler
    
    Retourne : X (features), y (target si donnée), scaler
    """
    df_clean = df.copy()

    # 1. Supprimer les colonnes inutiles (ex: noms de communes, URL, etc.)
    if drop_cols is not None:
        df_clean.drop(columns=drop_cols, inplace=True, errors='ignore')

    # 2. Supprimer les colonnes entièrement vides ou à une seule valeur
    df_clean.dropna(axis=1, how='all', inplace=True)
    nunique = df_clean.nunique()
    df_clean = df_clean.loc[:, nunique > 1]

    # 3. Séparer X et y si target est présente
    if target_column and target_column in df_clean.columns:
        y = df_clean[target_column]
        X = df_clean.drop(columns=[target_column])
    else:
        y = None
        X = df_clean

    # 4. Encoder les colonnes catégorielles (one-hot)
    X = pd.get_dummies(X, drop_first=True)

    # 5. Remplacer les NaN restants par la moyenne
    X.fillna(X.mean(), inplace=True)

    # 6. Normalisation si demandé
    scaler = None
    if normalize:
        scaler = StandardScaler()
        X = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)

    return X, y, scaler
