# Getting the data

The dataset is licensed [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/), which does not allow sharing a modified version. The standardized Excel file is therefore not included here, but you can recreate it in about a minute:

1. Download `HRDataset_v14.csv` from [Human Resources Data Set (Kaggle)](https://www.kaggle.com/datasets/rhuebner/human-resources-data-set).
2. Save it in this folder.
3. From the repository root, run:

   ```bash
   pip install pandas openpyxl
   python scripts/prepare_dataset.py
   ```

This creates `data/hr-dataset.xlsx` (sheet `workforce`, 311 rows, 26 columns), the file the Power BI model reads. Column meanings are in the [data dictionary](../docs/data-dictionary.md).
