# Market Basket Analysis using FP-Growth

This project applies the FP-Growth algorithm to a retail transaction dataset to find frequent itemsets. FP-Growth uses a compressed frequent-pattern tree rather than generating candidate itemsets in the same way as Apriori.

## Dataset

The repository contains `Market_Basket_Optimisation.csv`. The script reads it with pandas and passes the rows to `mlxtend.preprocessing.TransactionEncoder`.

## Workflow

1. Load the CSV.
2. Fit and apply `TransactionEncoder`.
3. Build a one-hot encoded pandas DataFrame.
4. Run `mlxtend.frequent_patterns.fpgrowth` with `min_support=0.001` and `use_colnames=True`.
5. Display the resulting frequent itemsets.

## Technology

- Python
- pandas
- mlxtend (`TransactionEncoder` and `fpgrowth`)

## Run locally

```bash
git clone https://github.com/KARTHIKEYAN-GHOST/Market_Basket_Analysis_using_FP-Growth_Algorithm.git
cd Market_Basket_Analysis_using_FP-Growth_Algorithm

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install pandas mlxtend
```

The script currently reads `/content/Market_Basket_Optimisation.csv`, a Google Colab path. Change it to:

```python
df = pd.read_csv("Market_Basket_Optimisation.csv")
```

Run:

```bash
python fp_growth_implementation.py
```

## Output

The `fpgrowth` call returns a DataFrame of frequent itemsets and their support values. The current script does not generate association rules or save the result to a file.

## Notes

`min_support=0.001` is a relatively low threshold and may return many itemsets. Tune it according to the number of transactions and the usefulness of the resulting patterns. Frequent co-occurrence does not imply causation.
