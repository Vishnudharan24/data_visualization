import pandas as pd
import numpy as np

array_ven_ven = pd.DataFrame({
    "marks": [45, 0, 65, 72]
})

array_ven_ven.loc[1] = np.nan
# print(array_ven_ven, end="\n \n")

# print(array_ven_ven.isnull(), end='\n \n')

# print(array_ven_ven.isnull().sum(), end = "\n \n")

array_vishnu_vishnu = array_ven_ven.dropna()
# print(array_vishnu_vishnu)

array_venma_venma = array_ven_ven.fillna(0)
print(array_venma_venma)
