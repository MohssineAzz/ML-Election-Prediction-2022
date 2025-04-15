import pandas as pd

def load_merged_data(dataset_path="dataset/"):
    print("Chargement des fichiers...")

    # Lecture des fichiers
    revenus = pd.read_excel(f"{dataset_path}Niveau_de_vie_2013_a_la_commune-Global_Map_Solution.xlsx")
    communes = pd.read_csv(f"{dataset_path}communes-france-2022.csv", dtype=str, low_memory=False)
    age = pd.read_excel(f"{dataset_path}age-insee-2020.xlsx")
    insee = pd.read_excel(f"{dataset_path}MDB-INSEE-V2.xls")

    # Renommage pour avoir une clé commune
    revenus.rename(columns={"Code Commune": "insee_code"}, inplace=True)
    communes.rename(columns={"code_insee": "insee_code"}, inplace=True)
    age.rename(columns={"INSEE": "insee_code"}, inplace=True)
    insee.rename(columns={"CODGEO": "insee_code"}, inplace=True)

    # Fusion progressive
    base = communes.copy()
    base = base.merge(revenus, on="insee_code", how="left")
    base = base.merge(age, on="insee_code", how="left")
    base = base.merge(insee, on="insee_code", how="left")

    print(f"Fusion terminée : {base.shape[0]} lignes, {base.shape[1]} colonnes")
    return base
