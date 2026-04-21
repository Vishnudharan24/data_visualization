import pandas as pd

index = [["IT", "IT", "CSE"],
         ["A", "B", "C"]]

Ven_array = pd.DataFrame({
    "marks" : [95, 96, 97]
}, index=index)

# print(Ven_array, end = "\n \n")
# print(Ven_array.loc["IT", "A"])

index = pd.MultiIndex.from_tuples(
    [("IT", "A"),
     ("IT", "B"),
     ("CSE", "A"),
     ("CSE", "B")],
     names= ("Departments", "Section")
)

ven_ma = pd.DataFrame({
    "Marks": [90, 91, 92, 93]
}, index=index)

# print(ven_ma, end="\n \n")

# Indexing

ven_ma = ven_ma.sort_index()
# print(ven_ma, end="\n \n")

# print(ven_ma.loc[(slice(None), "A"), :])
# print(ven_ma.loc["IT" : "CSE"])

# print(ven_ma.loc[("IT", "A")])

# Swapping - we can pass the name of the levels to swap and also the axis to swap

# print(ven_ma.swaplevel(), end = " \n \n") 

# reset_index - The reset_index() method in pandas is used to reset the index of a DataFrame. It moves the current index (or levels of a MultiIndex) 
# back to the DataFrame as columns and replaces the index with the default integer index.

# print(ven_ma.reset_index(), end = " \n \n") 

# reset_index parameters

# Parameters:
# level:

# Specifies which levels of a MultiIndex to reset.
# If None (default), all levels are reset.
# Can be a single level name, integer, or a list of levels.

# drop:

# If True, the index is reset but not added as columns in the DataFrame.
# Default is False.

# inplace:

# If True, modifies the DataFrame in place and does not return a new DataFrame.
# Default is False.
# col_level:

# If the columns have multiple levels, this specifies which level the new columns should be inserted into.

# col_fill:

# If the columns have multiple levels, this specifies the value to use for the other levels when inserting the new columns.

ven_reset = ven_ma.reset_index(drop=False)
# print(ven_reset, end = "\n \n")

# Ensure the columns 'Departments' and 'Section' exist before setting them as the index
ven_reset = ven_ma.reset_index()  # Reset the index to make 'Departments' and 'Section' columns

# set_index - Convert columns back into MultiIndex
ven_reset.set_index(["Departments", "Section"], inplace=True)  # Convert columns back into MultiIndex
# print(ven_reset)





