import sys
import pandas as pd

print('arguments', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({
    "Day": [1, 2, 3],
    "num_passengers": [4, 5, 6]
})

df['month'] = month

df.to_parquet(f"output_{month}.parquet")

print(f"hello pipeline, month: {month}")
print(df)