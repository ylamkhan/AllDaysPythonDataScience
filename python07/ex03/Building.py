import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from dotenv import load_dotenv
import psycopg2
import seaborn as sns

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

def get_frequency_data(conn):
    """Get frequency data from the database."""
    try:
        sql_query = """
            SELECT
                user_id,
                COUNT(*) AS frequency
            FROM
                customers
            WHERE
                event_type = 'purchase'
            GROUP BY
                user_id;
        """
        df = pd.read_sql_query(sql_query, conn)
        print("\033[92mFrequency data fetched successfully!\033[0m")
        return df
    except Exception as e:
        print(f"\033[91mError fetching frequency data: {e}\033[0m")
        return None

def get_monetary_data(conn):
    """Get monetary data from the database."""
    try:
        sql_query = """
            SELECT user_id, SUM(price) as total_spent
            FROM customers
            WHERE event_type = 'purchase'
            GROUP BY user_id
        """
        df = pd.read_sql_query(sql_query, conn)
        print("\033[92mMonetary data fetched successfully!\033[0m")
        return df
    except Exception as e:
        print(f"\033[91mError fetching monetary data: {e}\033[0m")
        return None

def create_histograms(conn, save_plot=False, show_plot=True):
    """
    Connects to a PostgreSQL database, fetches frequency and monetary data,
    and plots the result as histograms and a bar chart.
    
    Args:
        conn: A database connection object.
        save_plot: Boolean to save the plot as PNG file.
        show_plot: Boolean to display the plot.
    """
    try:
        df_frequency = get_frequency_data(conn)
        df_monetary = get_monetary_data(conn)
        
        if df_frequency is None or df_monetary is None:
            print("\033[91mFailed to fetch data from database.\033[0m")
            return
        
        frequency = [freq for freq in df_frequency['frequency'].tolist() if freq <= 40]
        monetary = df_monetary['total_spent'].tolist()

        fig, axs = plt.subplots(1, 2, figsize=(15, 6))
        fig.patch.set_facecolor('#ffffff')
        axs[0].set_facecolor('#dee2e6')
        for ax in axs:
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
        axs[0].set_xlim(0, 40)
        axs[0].set_xticks(range(0, 41, 10))
        axs[0].set_title('Frequency distribution of the number of orders per customer', 
                        color='#333333', fontweight='bold', pad=20)
        axs[0].set_xlabel('frequency', color='#555555')
        axs[0].set_ylabel('customers', color='#555555')
        for ax in axs:
            ax.tick_params(axis='x', colors='#555555')
            ax.tick_params(axis='y', colors='#555555')
        axs[0].set_ylim(0, 80000)
        for ax in axs:
            ax.grid(True, linestyle='-', alpha=1, color='#ffffff', zorder=0)
            ax.set_axisbelow(True)
            ax.yaxis.grid(True, linestyle='-', alpha=0.7)
        n_freq, bins_freq, patches_freq = axs[0].hist(frequency, bins=5, edgecolor='k', alpha=0.8, color='#87CEEB', rwidth=0.8)
        colors_freq = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
        for patch, color in zip(patches_freq, colors_freq):
            patch.set_facecolor(color)
        bins_monetary = [0, 50, 100, 150, 200, 250]
        labels_monetary = [f'{bins_monetary[i]}-{bins_monetary[i+1]-1}' for i in range(len(bins_monetary)-1)]
        
        monetary_series = pd.Series(monetary)
        monetary_binned = pd.cut(monetary_series, bins=bins_monetary, right=False, labels=labels_monetary)
        monetary_counts = monetary_binned.value_counts().sort_index()

        x_pos = np.arange(len(monetary_counts))
        colors_mon = ['#FF9FF3', '#54A0FF', '#5F27CD', '#00D2D3', '#FF9F43']
        x_pos = np.arange(len(labels_monetary))
        sns.barplot(x=labels_monetary, y=monetary_counts, ax=axs[1], palette="vlag", edgecolor='k')
        axs[1].set_title('Frequency distribution of the purchase prices per customer', 
                         color='#333333', fontweight='bold', pad=20)
        axs[1].set_xlabel('Monetary value in Altairian Dollars (A$)', color='#555555')
        axs[1].set_ylabel('Count of customers', color='#555555')
        axs[1].set_ylim(0, 80000)
        axs[1].set_xticklabels(labels_monetary, rotation=45, ha='right')
        axs[1].spines['top'].set_visible(False)
        axs[1].spines['right'].set_visible(False)
        axs[1].grid(axis='y', linestyle='-', alpha=0.7, color='#ffffff')
        axs[1].grid(axis='x', linestyle='-', alpha=0.7, color='#ffffff')
        axs[1].set_facecolor('#dee2e6')
        plt.tight_layout()
        if save_plot:
            plt.savefig('frequency_monetary_distribution.png', dpi=300, bbox_inches='tight')
            # print("\033[92mPlot saved as 'frequency_monetary_distribution.png'\033[0m")
        if show_plot:
            plt.show()
        print("\033[92mCharts successfully created!\033[0m")
    except Exception as e:
        print(f"\033[91mError creating histograms: {e}\033[0m")

def main():
    conn = connect_db()
    if conn:
        try:
            create_histograms(conn, save_plot=True, show_plot=True)
        except KeyboardInterrupt:
            print("\n\033[93mOperation cancelled by user.\033[0m")
        finally:
            conn.close()
            print("\033[92mDatabase connection closed.\033[0m")
    else:
        print("\033[91mFailed to connect to the database.\033[0m")

if __name__ == "__main__":
    main()