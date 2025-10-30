import duckdb

file_path = "data/takehome_images.parquet"

# DuckDB reads Parquet directly
df = duckdb.query(f"SELECT * FROM '{file_path}'").to_df()

# Save to JSON
df.to_json("data/takehome_images.json", orient="records")

# Or save to CSV
df.to_csv("data/takehome_images.csv", index=False)

print("✅ Converted with DuckDB")
