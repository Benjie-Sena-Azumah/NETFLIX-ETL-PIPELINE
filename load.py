import pandas as pd


def load_data(titles_df, genres_df):
    """Load data into SQLite and export to CSV."""
    db_path = "netflix.db"

    # --- Write to SQLite ---
    conn = sqlite3.connect(db_path)
    titles_df.to_sql("titles", conn, if_exists="replace", index=False)
    genres_df.to_sql("genres", conn, if_exists="replace", index=False)

    # --- Validate with SQL queries ---
    print(f"\n--- LOAD COMPLETE (SQLite: {db_path}) ---")

    conn.close()



    return df