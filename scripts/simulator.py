import csv
import time
import random
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

DATA_FILE = "sensor_data.csv"
IMAGE_FILE = "images/temp_monitor.png"

def generate_mock_data(num_samples=50):
    os.makedirs("images", exist_ok=True)
    with open(DATA_FILE, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "temperature"])
        
        base_temp = 25.0
        for i in range(num_samples):
            # Simulate temperature fluctuations with some random noise
            temp = base_temp + random.uniform(-1.5, 1.5) + (i * 0.05)
            writer.writerow([i * 1000, round(temp, 2)])

def process_and_plot():
    timestamps = []
    temperatures = []
    
    with open(DATA_FILE, mode='r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            timestamps.append(int(row["timestamp"]) / 1000.0)
            temperatures.append(float(row["temperature"]))
            
    plt.figure(figsize=(10, 5))
    plt.plot(timestamps, temperatures, marker='o', color='b', linestyle='-')
    plt.title("Embedded Temperature Sensor Monitor")
    plt.xlabel("Time (seconds)")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.savefig(IMAGE_FILE)
    plt.close()

if __name__ == "__main__":
    generate_mock_data()
    process_and_plot()
    print("Mock data generated and chart saved.")
