import pandas as pd
from io import StringIO
import requests

URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"

def main():
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    df = pd.read_csv(StringIO(r.text))
    print("Shape:", df.shape)
    print("\nFirst 5 rows:")
    print(df.head())
    print("\nSummary:")
    print(df.describe())

if __name__ == "__main__":
    main()
