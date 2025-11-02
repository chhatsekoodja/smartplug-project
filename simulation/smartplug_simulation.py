import csv, datetime, json, random, time, os

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
os.makedirs(OUT_DIR, exist_ok=True)
CSV_PATH = os.path.join(OUT_DIR, "power_data.csv")

def generate_power_reading():
    return random.randint(0, 150)

def run_simulation(samples=10, sleep_seconds=0.5):
    idle_counter = 0
    for i in range(samples):
        t = datetime.datetime.utcnow()
        power = generate_power_reading()
        with open(CSV_PATH, "a", newline="") as f:
            writer = csv.writer(f)
            if f.tell() == 0:
                writer.writerow(["timestamp", "power_w"])
            writer.writerow([t.isoformat(), power])
        print(f"[{i+1}] Power: {power}W")
        if power < 10:
            idle_counter += 1
            if idle_counter >= 3:
                print("⚠️  Appliance idle... auto-shutdown triggered.")
                break
        else:
            idle_counter = 0
        time.sleep(sleep_seconds)
    print("Simulation complete! File saved at:", CSV_PATH)

if __name__ == "__main__":
    run_simulation(10, 0.5)
