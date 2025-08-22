import pandas as pd
from sqlalchemy import create_engine
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import numpy as np
import psycopg2
import os
from dotenv import load_dotenv
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D


load_dotenv()
db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")

if not all([db_user, db_password, db_host, db_port, db_name]):
    print("Database credentials not found. Make sure your .env file is correct.")
    exit()

try:
    engine = create_engine(f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')
    rfm_query = """
    WITH customers AS (
        SELECT user_id, event_time, price
        FROM customers
        WHERE event_type = 'purchase'
    )
    SELECT
        user_id,
        ('2023-03-01'::date - MAX(event_time)::date) AS recency,
        COUNT(event_time) AS frequency,
        SUM(price) AS monetary
    FROM customers
    GROUP BY user_id;
    """
    rfm_df = pd.read_sql(rfm_query, engine)
    if rfm_df.empty:
        print("No data returned from the query. Please check your database and table name.")
        exit()

    rfm_features = rfm_df[['recency', 'frequency', 'monetary']]
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm_features)
    optimal_k = 3
    kmeans = KMeans(n_clusters=optimal_k, init='k-means++', random_state=42, n_init=10)
    clusters = kmeans.fit_predict(rfm_scaled)
    rfm_df['cluster'] = clusters
    cluster_analysis = rfm_df.groupby('cluster')[['recency', 'frequency', 'monetary']].mean()
    print("\nCluster Characteristics (Averages):")
    print(cluster_analysis)
    cluster_map = {
        0: 'Inactive Customers',
        1: 'Loyal Customers',
        2: 'New Customers',
    }
    rfm_df['cluster_name'] = rfm_df['cluster'].map(cluster_map)
    print("\nCustomer Segments created.")
    plt.figure(figsize=(12, 7))
    cluster_counts = rfm_df['cluster_name'].value_counts()
    cluster_counts.plot(kind='barh', color=['#f2cba6', '#c0c0c0', '#76b8a1'])
    for index, value in enumerate(cluster_counts):
        plt.text(value, index, f' {value}', va='center')
    plt.title('Number of Customers by Segment')
    plt.xlabel('Number of Customers')
    plt.ylabel('Segment')
    plt.gca().invert_yaxis()
    plt.savefig('customer_segments_barchart.png')
    print("Segment bar chart saved as customer_segments_barchart.png")
    fig, ax = plt.subplots(figsize=(12, 8))
    fig.patch.set_facecolor('#ffffff')
    ax.set_facecolor('#dee2e6')
    sns.scatterplot(
        data=rfm_df,
        x='recency',
        y='monetary',
        hue='cluster_name',
        palette=sns.color_palette("husl", 8),
        s=60
    )
    plt.title('Customer Segments by Recency and Monetary Value')
    plt.xlabel('Recency (Days since last purchase)')
    plt.ylabel('Monetary (Total Spend)')
    plt.yscale('log')
    plt.grid(True, linestyle='-', alpha=1, color='#ffffff', zorder=0)
    ax.set_axisbelow(True)
    plt.legend(title='Customer Segment', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig('segments_scatterplot.png')
    print("Segment scatter plot saved as segments_scatterplot.png")

except Exception as e:
    print(f"An error occurred: {e}")                                