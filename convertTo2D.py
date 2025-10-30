import pandas as pd
import umap
from sklearn.cluster import KMeans

df = pd.read_parquet("data/takehome_images.parquet", engine="fastparquet")

embeddings = list(df['avg_embedding'])

reducer = umap.UMAP(n_components=2, random_state=42)
embedding_2d = reducer.fit_transform(embeddings)

df['x'] = embedding_2d[:, 0]
df['y'] = embedding_2d[:, 1]

kmeans = KMeans(n_clusters=5, random_state=42)
df['cluster'] = kmeans.fit_predict(embeddings) 

df[['image', 'x', 'y', 'batch_number', 'plate_number',
    'ldh', 'concentration_uM', 'is_control', 'cluster']] \
  .to_json("takehome_images_2d.json", orient="records")

print("Saved takehome_images_2d.json with cluster labels.")
