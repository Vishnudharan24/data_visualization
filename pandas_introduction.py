import pandas as pd

#1D Labelled array
array1 = pd.Series([10, 20, 30, 40], index=['a', 'b', 'c', 'd'])

# print(array1)

#2D Excel like object

array2 = pd.DataFrame({
    "Name": ["Vishnu", "Venma"],
    "age": [19, 20],
    "marks" : [1000, 0]
}, index = ['a', 'b'])

# print(array2)'

# print(array2.loc["a" : "b"])

# print(array2.iloc[1, 0], end = "\n")


# print(array2.loc["a":"b"])

#arithmetic operation
array3 = array2["marks"] + 5
# print(array3)

#Applying Functions
array4 = array2["marks"].apply(lambda x : "I luv ven" if x >= 1000 else "I hate vishnu")  
# print(array4)

#Index Preservation and alignment
s1 = pd.Series([10,20,30], index=['a','b','c'])
s2 = pd.Series([1,2,3], index=['b','c','d'])

s3 = s1 + s2
# print(s3)

# Pandas align data according to the index labels automatically

# interpolate() - it creates an estimate from nearby values

# forwardfill - ffill() --> Fill missing value using previous valid value.

# backwardfill - bfill() --> Fill missing value using next valid value.
