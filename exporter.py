import pandas as pd
import os

def save_data(data, filename="output/data"):
    os.makedirs("output", exist_ok=True)

    df = pd.DataFrame(data)

    csv_file = f"{filename}.csv"
    excel_file = f"{filename}.xlsx"

    df.to_csv(csv_file, index=False)
    df.to_excel(excel_file, index=False)

    print(f"Saved: {csv_file}, {excel_file}")
