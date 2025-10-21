import pandas as pd
import os
from openpyxl import load_workbook


output = input("Voer het path in voor de Excel-uitvoer (bijv. /home/user/Downloads: ")
name = input("voer de naam van het bestand in (bijv. ygwJ3V1G.xlsx): ")
outfolder = input("voer de map in waar de bestanden moeten worden opgeslagen (bijv. /home/user/Downloads/): ")

output = os.path.join(output, name)

df = pd.read_excel(output)

#/home/daann/Downloads/
#ygwJ3V1G.xlsx
#/home/daann/Downloads/

groepen = df['Groep'].unique()
gewenste_volgorde = [
    'leiding',
    'Miniclub',
    'speelclub (jongens en meisjes)',
    'kwiks',
    'rakkers',
    'Tippers',
    'Toppers',
    'Tiptiens',
    'Kerels',
    'Aspiranten (jongens en meisjes)',
]
voorkeurs_groepen = [g for g in gewenste_volgorde if g in groepen]
andere_groepen = sorted([g for g in groepen if g not in gewenste_volgorde])
groepen = voorkeurs_groepen + andere_groepen

kolommen_verwijderen = [
    'Geslacht', 'Betalingsdatum', 'Verzekerd', 'Attest', 'Rijksregisternummer',
    'Secundaire rol', 'Inschrijvingsdatum', 'Sociaal tarief'
]

df = df.drop(columns=[k for k in kolommen_verwijderen if k in df.columns])

nieuwe_volgorde = [
    'Groep', 'Voornaam', 'Achternaam', 'Emailadres lid', 'Telefoon lid',
    'Straat', 'Huisnummer', 'Postcode', 'Plaats', 'Geboortedatum',
    'Emailadres ouders', 'Telefoon ouders', 'Secundaire voornaam',
    'Secundaire achternaam', 'Secundair telefoonnummer', 'Secundair emailadres'
]

df = df[[c for c in nieuwe_volgorde if c in df.columns]]


output_path = os.path.join(outfolder, "groups_split.xlsx")

with pd.ExcelWriter(output_path, engine="xlsxwriter") as writer:
    for groep in groepen:
        groep_df = df[df['Groep'] == groep]
        groep_df.to_excel(writer, sheet_name=str(groep), index=False)

        worksheet = writer.sheets[str(groep)]
        for idx, col in enumerate(groep_df.columns):
            max_len = max(
                groep_df[col].astype(str).map(len).max() if not groep_df[col].empty else 0,
                len(col)
            ) + 2
            worksheet.set_column(idx, idx, max_len)

print(f"Bestand opgeslagen als: {output_path}")