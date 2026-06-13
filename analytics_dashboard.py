import pandas as pd
import matplotlib.pyplot as plt

FILE = "data/location_log.csv"

def load_data():
    df = pd.read_csv(FILE, on_bad_lines='skip')  # 🔥 FIX

    # Clean column names
    df.columns = [col.strip() for col in df.columns]

    # Convert safely
    df['Timestamp'] = pd.to_datetime(df['Timestamp'], errors='coerce')
    df['Distance_KM'] = pd.to_numeric(df['Distance_KM'], errors='coerce')
    df['Latitude'] = pd.to_numeric(df['Latitude'], errors='coerce')
    df['Longitude'] = pd.to_numeric(df['Longitude'], errors='coerce')

    # Drop invalid rows
    df = df.dropna()

    return df

def plot_distance(df):
    plt.figure()
    plt.plot(df['Timestamp'], df['Distance_KM'], marker='o')
    plt.title("Distance Over Time")
    plt.xlabel("Time")
    plt.ylabel("KM")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_location(df):
    plt.figure()
    plt.plot(df['Longitude'], df['Latitude'], marker='o')
    plt.title("Vehicle Movement Path")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.grid()
    plt.show()

def plot_status(df):
    plt.figure()
    df['Status'].value_counts().plot(kind='bar')
    plt.title("Status Distribution")
    plt.xlabel("Status")
    plt.ylabel("Count")
    plt.show()

def run_dashboard():
    df = load_data()

    print("✅ Data Loaded Successfully")
    print(df.head())

    plot_distance(df)
    plot_location(df)
    plot_status(df)

if __name__ == "__main__":
    run_dashboard()