import pandas as pd

a = {
    'col_1' : [32, 21, 43],
    'col_2' : [211, 44,421]
}
df = pd.DataFrame(a)
df.to_csv(r'data/data_file_3.csv')