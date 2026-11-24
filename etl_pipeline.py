import pandas as pd 
import sqlite3
import urllib.request
import os


def extract_data():
    url = "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2021/2021-04-20/netflix_titles.csv"
    csv_path= "netflix_titles_raw.csv"

    if not os.path.exists(csv_path):

         print ("Downloading the dataset")
         urllib.request.urlretrieve(url, csv_path)
         print("Download complete.")
    else:
        print ("File already exists")     
        
    df=pd.read_csv (csv_path)
    print ("Shape : ", df.shape)
     
    return df



if __name__ == "__main__":
    raw_df =extract_data()
   


   