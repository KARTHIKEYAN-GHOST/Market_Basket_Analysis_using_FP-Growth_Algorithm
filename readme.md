# Market Basket Analysis using FP-Growth Algorithm

    This project performs Market Basket Analysis using the FP-Growth (Frequent Pattern Growth) algorithm to identify frequently co-occurring items in transactional data.

    The implementation uses the mlxtend library on a retail transaction dataset.

## Problem Statement

    Retail and e-commerce businesses want to understand which products are frequently purchased together in order to:

    Design product bundles

    Improve cross-selling strategies

    Optimize shelf placement

    FP-Growth efficiently discovers these patterns without expensive candidate generation.

## Dataset

    File: Market_Basket_Optimisation.csv

    Each row represents a transaction

    Each column contains an item (empty cells represent no purchase)

## Tech Stack

    Python

    pandas

    mlxtend

    TransactionEncoder

    Algorithm: FP-Growth

## FP-Growth:

    Compresses transactions into an FP-Tree

    Avoids candidate generation (unlike Apriori)

    Scales better for large datasets

## Workflow

    Load transactional dataset

    Encode transactions into one-hot format

    Apply FP-Growth algorithm

    Extract frequent itemsets based on support