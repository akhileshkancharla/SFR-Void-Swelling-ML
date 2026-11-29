import pandas as pd
from pathlib import Path

root = Path(r"F:\NR ML\research\open_datasets")
for path in sorted(root.iterdir()):
    if path.suffix not in {".xlsx", ".csv"}:
        continue
    print("\nFILE", path.name)
    if path.suffix == ".xlsx":
        book = pd.ExcelFile(path)
        print("SHEETS", book.sheet_names)
        for sheet in book.sheet_names:
            data = pd.read_excel(path, sheet_name=sheet)
            print("SHEET", sheet, "SHAPE", data.shape)
            print("COLS", list(data.columns))
            print(data.head(3).to_string(index=False, max_cols=30))
    else:
        data = pd.read_csv(path, encoding="latin1")
        print("SHAPE", data.shape, "COLS", list(data.columns))
        print(data.head(3).to_string(index=False, max_cols=30))
