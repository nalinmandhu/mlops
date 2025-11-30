import pandas as pd

a = {
    'col_1' : [32, 21, 43, 22, 11, 13],
    'col_2' : [211, 44,421, 1,2, 11]
}
df = pd.DataFrame(a)
df.to_csv(r'data/data_file_2.csv')