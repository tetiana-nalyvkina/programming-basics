import pandas as pd
import requests

genes = ["BRCA1", "BRCA2", "TP53", "EGFR", "MYC", "KRAS", "CFTR", "HBB"]
rows = []

for symbol in genes:
    url = f"https://rest.ensembl.org/lookup/symbol/homo_sapiens/{symbol}"
    r = requests.get(url, headers={"Content-Type": "application/json"})
    r.raise_for_status()
    g = r.json()
    rows.append({"gene": symbol, "chromosome": g["seq_region_name"],
                 "length": g["end"] - g["start"] + 1})

df = pd.DataFrame(rows)
df.to_csv("genes.csv", index=False)