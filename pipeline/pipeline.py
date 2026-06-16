import sys
import pandas as pd

df = pd.DataFrame({"A": [1,2], "B": [3,4]})
day = int(sys.argv[1])
df["day"] = day
print(f"{df.head()},hello world day:{day}")
df.to_parquet(f"output_day_{day}.parquet")