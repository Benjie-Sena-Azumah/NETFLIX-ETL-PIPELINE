from etl_pipeline import extract_data
from transform import transform_data
from load import load_data

raw_df=extract_data()
titles_df, genres_df =transform_data(raw_df)
load_data(titles_df, genres_df)