import pandas as pd


def transform_data(df):

    df=df.copy()

    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")
    df["date_added"] = df["date_added"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Unknown")

    # cleaning the date column, converting to actual date type and separating the month and year into separate columns
    df["date_added_new"] = pd.to_datetime( df["date_added"], format="mixed", errors="coerce")
    df["year_added"] = df["date_added_new"].dt.year.astype("Int64")
    df["month_added"] = df["date_added_new"].dt.month.astype("Int64")

    
    # Split duration into value and unit
    df["duration_value"] = df["duration"].str.extract(r"(\d+)").astype(float)
    df["duration_unit"] = df["duration"].apply(
        lambda x: "min" if "min" in str(x) else ("Seasons" if "Season" in str(x) else "Unknown")
    )

    # Extract primary country (first listed)
    df["primary_country"] = df["country"].apply(
        lambda x: x.split(",")[0].strip() if x != "Unknown" else "Unknown"
    )

    # Expanding genres into a separate table
    genres_df = df[["show_id", "listed_in"]].copy()
    genres_df["genre"] = genres_df["listed_in"].str.split(", ")
    genres_df = genres_df.explode("genre")
    genres_df = genres_df[["show_id", "genre"]].reset_index(drop=True)

    # Final columns for titles table
    titles_df = df[[
        "show_id", "type", "title", "director", "cast", "country",
        "primary_country", "date_added_new", "release_year", "rating",
        "duration_value", "duration_unit", "year_added", "month_added",
        "description"
    ]].copy()

    titles_df = titles_df.rename(columns={"date_added_new": "date_added"})

    print(f"Titles table shape: {titles_df.shape}")
    print(f"Genres table shape: {genres_df.shape}")
    print (titles_df.head())

    return titles_df, genres_df
     

