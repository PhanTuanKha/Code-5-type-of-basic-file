import pandas as pd
from pyarrow.dataset import dataset

df=pd.read_csv("../dataset/SalesTransactions.txt", encoding='utf-8', dtype='unicode', sep="\t", low_memory=False)
print(df)
