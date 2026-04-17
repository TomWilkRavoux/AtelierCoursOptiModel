import pandas as pd

# Lire avec séparateur | et en précisant le séparateur décimal
df = pd.read_csv('./asset/ValeursFoncieres-2024.txt', 
                 sep='|', 
                 encoding='latin-1',
                 low_memory=False,
                 decimal=',')  # virgule = décimale dans les DVF

# Sauvegarder en CSV avec séparateur ; pour éviter les conflits avec les décimales
df.to_csv('./asset/valeurs_foncieres_2024.csv', 
          index=False, 
          sep=';',              # point-virgule comme séparateur
          encoding='utf-8-sig') # utf-8-sig pour bien ouvrir dans Excel

print(f"Conversion terminée ! {len(df)} lignes, {len(df.columns)} colonnes")