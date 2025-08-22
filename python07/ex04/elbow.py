import psycopg2
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
import numpy as np
import os
from dotenv import load_dotenv
import pandas as pd


def connect_db():
    """Connect to the PostgreSQL database."""
    try:
        load_dotenv()
        conn = psycopg2.connect(
            dbname=os.getenv('DB_NAME'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            host=os.getenv('DB_HOST'),
            port=os.getenv('DB_PORT')
        )
        print("\033[92mConnected to the database successfully!\033[0m")
        return conn
    except Exception as e:
        print(f"\033[91mError connecting to the database: {e}\033[0m")
        return None


def get_data(conn):
    """Fetch data from the database."""
    try:
        sql_query = """
            SELECT user_id, COUNT(*) AS purchases
            FROM customers
            WHERE event_type = 'purchase'
            GROUP BY user_id
            ORDER BY purchases DESC;
        """
        df = pd.read_sql_query(sql_query, conn)
        print("\033[92mData fetched successfully!\033[0m")
        return df
    except Exception as e:
        print(f"\033[91mError fetching data: {e}\033[0m")
        return None

def elbow_method(data):
    """Apply the elbow method to determine the optimal number of clusters."""
    wss = []
    for k in range(1, 11):
        kmeans = KMeans(n_clusters=k, random_state=0, n_init=10).fit(data)
        wss.append(kmeans.inertia_)

    fig, ax = plt.subplots(figsize=(8, 5))
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#dee2e6')
    ax.plot(range(1, 11), wss, linestyle='-', color='royalblue', markersize=8)
    ax.plot(range(1, 11), wss, color='royalblue')
    ax.set_title("The Elbow Method", fontsize=14, color="#333")
    ax.set_xlabel("Number of Clusters (k)", fontsize=12)
    ax.set_ylabel("Within-Cluster Sum of Squares (WSS)", fontsize=12)
    ax.grid(True, linestyle='-', alpha=1, color='#ffffff', zorder=0)
    ax.set_axisbelow(True)
    plt.tight_layout()
    plt.show()


def main():
    conn = connect_db()
    if conn is None:
        return

    df = get_data(conn)
    if df is None or df.empty:
        print("\033[93mNo data found.\033[0m")
        return
    data_array = np.array([[row[1]] for row in df.itertuples(index=False)])
    elbow_method(data_array)

    conn.close()
if __name__ == "__main__":
    main()