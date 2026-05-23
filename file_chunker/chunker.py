import pandas as pd
import os

input_files = [
    r"C:\Users\viszo\Documents\Personal\BME\bi-hf-taxi-trips\archive\yellow_tripdata_2016-01.csv",
    r"C:\Users\viszo\Documents\Personal\BME\bi-hf-taxi-trips\archive\yellow_tripdata_2016-02.csv",
    r"C:\Users\viszo\Documents\Personal\BME\bi-hf-taxi-trips\archive\yellow_tripdata_2016-03.csv",
]

output_dir = r"C:\Users\viszo\Documents\Personal\BME\bi-hf-taxi-trips\chunks\pending"
os.makedirs(output_dir, exist_ok=True)

chunk_size = 500000
chunk_index = 1

for f in input_files:
    for chunk in pd.read_csv(f, chunksize=chunk_size):
        chunk.to_csv(f"{output_dir}\\chunk_{chunk_index:04d}.csv", index=False)
        chunk_index += 1

print(f"{chunk_index - 1} chunk fájl létrehozva.")