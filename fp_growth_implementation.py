import pandas as pd
from mlxtend.preprocessing import TransactionEncoder

df=pd.read_csv('/content/Market_Basket_Optimisation.csv')

te=TransactionEncoder()
te_ary=te.fit(df).transform(df)
ds=pd.DataFrame(te_ary,columns=te.columns_)
print(ds)

from mlxtend.frequent_patterns import fpgrowth
fpgrowth(ds,min_support=0.001,use_colnames=True)