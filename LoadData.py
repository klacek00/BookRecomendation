#LoadData.py
import pandas as pd
import kagglehub

ratings_path = kagglehub.dataset_download(
    "arashnic/book-recommendation-dataset",
    path="Ratings.csv",
)
ratings_df = pd.read_csv(ratings_path)
print(ratings_df.head())
print(ratings_df.shape)
