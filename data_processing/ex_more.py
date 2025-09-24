import pandas as pd

def top3_products_by_value(df):
    df['Value'] = df['UnitPrice'] * df['Quantity'] * (1 - df['Discount'])

    product_totals = df.groupby('ProductID')['Value'].sum()

    top3 = product_totals.sort_values(ascending=False).head(3)

    return top3

df = pd.read_csv("../dataset/SalesTransactions.csv")
result = top3_products_by_value(df)

print("Top 3 sản phẩm có giá trị cao nhất là:")
print(result)
