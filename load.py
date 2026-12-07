import pandas as pd
import sqlite3

def load_data(titles_df, genres_df):
    """Load data into SQLite and export to CSV."""
    db_path = "netflix.db"

    #  Write to SQLite
    conn = sqlite3.connect(db_path)
    titles_df.to_sql("titles", conn, if_exists="replace", index=False)
    genres_df.to_sql("genres", conn, if_exists="replace", index=False)

    # Validate with SQL queries 
    print(f"\n--- LOAD COMPLETE (SQLite: {db_path}) ---")
    result = conn.execute("SELECT COUNT(*) FROM titles").fetchone()
    print(f"Total titles: {result[0]}")

    result = conn.execute(
        "SELECT type, COUNT(*) as count FROM titles GROUP BY type"
    ).fetchall()
    print(f"By type: {result}")

    result = conn.execute(
        "SELECT genre, COUNT(*) as count FROM genres GROUP BY genre ORDER BY count DESC LIMIT 5"
    ).fetchall()
    print(f"Top 5 genres: {result}")
    conn.close()
    # Exporting  to CSV to Power BI visualization
    titles_df.to_csv("titles_clean.csv", index=False)
    genres_df.to_csv("genres_clean.csv", index=False)
    print(f"\nCSV files exported: titles_clean.csv, genres_clean.csv")

