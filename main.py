import time
import csv
from datetime import datetime
import math
import os
import requests

# ==============================
# CONFIGURATION
# ==============================

SAFE_LAT = 17.3850
SAFE_LON = 78.4867

GEOFENCE_RADIUS = 1.0

INTERVAL = 15

CSV_FILE = "data/location_log.csv"

THINGSPEAK_API_KEY = "QGPWJ7GDASIKGMRX"
THINGSPEAK_URL = "https://api.thingspeak.com/update"

os.makedirs("data", exist_ok=True)

# ==============================
# VEHICLE SYSTEM STATES
# ==============================

vehicle_state = "PARKED"
engine_locked = False

current_lat = SAFE_LAT
current_lon = SAFE_LON

step_counter = 0

# ==============================
# DISTANCE
# ==============================

def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))

    return R * c

# ==============================
# VEHICLE SIMULATION
# ==============================

def simulate_vehicle():
    global current_lat, current_lon, vehicle_state, step_counter

    step_counter += 1

    if step_counter < 5:
        vehicle_state = "PARKED"
    elif step_counter < 15:
        vehicle_state = "MOVING"
    elif step_counter < 20:
        vehicle_state = "WARNING"
    else:
        vehicle_state = "THEFT"

    if vehicle_state == "MOVING":
        current_lat += 0.0005
        current_lon += 0.0005

    elif vehicle_state == "WARNING":
        current_lat += 0.001
        current_lon += 0.001

    elif vehicle_state == "THEFT":
        current_lat += 0.005
        current_lon += 0.005

    return round(current_lat, 6), round(current_lon, 6), vehicle_state

# ==============================
# GEOFENCE
# ==============================

def check_geofence(lat, lon):
    distance = calculate_distance(SAFE_LAT, SAFE_LON, lat, lon)

    if distance <= GEOFENCE_RADIUS:
        return "SAFE", distance
    elif distance <= GEOFENCE_RADIUS * 1.5:
        return "WARNING", distance
    else:
        return "THEFT ALERT", distance

# ==============================
# ALERT SYSTEM
# ==============================

def trigger_alert(status):
    global engine_locked

    if status == "WARNING":
        print("⚠️ ALERT: Vehicle near boundary!")

    elif status == "THEFT ALERT":
        print("🚨 THEFT DETECTED!")
        activate_buzzer()
        send_notification()
        lock_engine()

# ==============================
# BUZZER (SIMULATION)
# ==============================

def activate_buzzer():
    print("🔔 BUZZER ON: Beep Beep Beep!")

# ==============================
# NOTIFICATION (SIMULATION)
# ==============================

def send_notification():
    print("📩 Notification Sent to Owner!")

# ==============================
# ENGINE LOCK SYSTEM
# ==============================

def lock_engine():
    global engine_locked

    if not engine_locked:
        engine_locked = True
        print("🔒 ENGINE LOCKED!")

def unlock_engine():
    global engine_locked

    engine_locked = False
    print("🔓 ENGINE UNLOCKED!")

# ==============================
# MAP LINK
# ==============================

def generate_map_link(lat, lon):
    return f"https://www.google.com/maps?q={lat},{lon}"

# ==============================
# CSV
# ==============================

def initialize_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([
                "Timestamp",
                "Latitude",
                "Longitude",
                "Distance_KM",
                "State",
                "Status",
                "Engine_Locked",
                "Map_Link"
            ])

def log_data(data):
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(data)

# ==============================
# CLOUD
# ==============================

def send_to_thingspeak(lat, lon, distance, status):
    try:
        payload = {
            "api_key": THINGSPEAK_API_KEY,
            "field1": lat,
            "field2": lon,
            "field3": round(distance, 3),
            "field4": status
        }

        requests.get(THINGSPEAK_URL, params=payload)

    except Exception as e:
        print("Cloud Error:", e)

# ==============================
# MAIN
# ==============================

def start_tracking():
    print("🚗 Vehicle Security System Started...\n")

    initialize_csv()

    while True:
        lat, lon, state = simulate_vehicle()

        status, distance = check_geofence(lat, lon)

        trigger_alert(status)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        map_link = generate_map_link(lat, lon)

        print("=" * 60)
        print(f"📅 Time       : {timestamp}")
        print(f"🚘 State      : {state}")
        print(f"📍 Latitude   : {lat}")
        print(f"📍 Longitude  : {lon}")
        print(f"📏 Distance   : {round(distance, 3)} KM")
        print(f"🚦 Status     : {status}")
        print(f"🔒 Engine     : {'LOCKED' if engine_locked else 'UNLOCKED'}")
        print(f"🗺️ Map Link  : {map_link}")
        print("=" * 60)

        log_data([
            timestamp,
            lat,
            lon,
            round(distance, 3),
            state,
            status,
            engine_locked,
            map_link
        ])

        send_to_thingspeak(lat, lon, distance, status)

        time.sleep(INTERVAL)

if __name__ == "__main__":
    start_tracking()