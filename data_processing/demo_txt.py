import pandas as pd
df = pd.read_csv("../dataset/SalesTransactions.txt",
                 encoding='utf-8', dtype='unicode',
                 sep='\t')
print(df)