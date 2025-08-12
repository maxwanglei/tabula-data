import pandas as pd
from benchmark.evaluate import compare_tables
import argparse

def main():
    parser = argparse.ArgumentParser(description="Compare two curation files and get a similarity score.")
    parser.add_argument("file1", help="The first file to compare (baseline).")
    parser.add_argument("file2", help="The second file to compare (target).")
    args = parser.parse_args()

    df1 = pd.read_csv(args.file1)
    df2 = pd.read_csv(args.file2)

    score = compare_tables(df1, df2)

    print(f"The similarity score between '{args.file1}' and '{args.file2}' is: {score}")

if __name__ == "__main__":
    main()
