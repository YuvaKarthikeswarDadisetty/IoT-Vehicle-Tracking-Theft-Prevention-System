# 🚗 IoT Vehicle Tracking & Theft Prevention System

## 📌 Overview

This project is an end-to-end IoT-based Vehicle Tracking and Theft Prevention System built using ESP32 (simulated in Wokwi), ThingSpeak Cloud, and a Streamlit Dashboard.

The system tracks vehicle location in real time, detects unauthorized movement using geofencing logic, and provides alerts through LED/buzzer simulation.

---

## 🎯 Objective

* Track vehicle location in real-time
* Detect theft using geofencing
* Send live data to cloud (ThingSpeak)
* Visualize data using dashboard
* Generate reports for analysis

---

## 🧠 Architecture

```
[GPS Simulation]
      ↓
[ESP32 (Wokwi)]
      ↓
[WiFi]
      ↓
[ThingSpeak Cloud]
      ↓
[Streamlit Dashboard]
      ↓
[User Monitoring + Alerts]
```

---

## ⚙️ Tech Stack

* ESP32 (Wokwi Simulation)
* ThingSpeak (Cloud IoT Platform)
* Python (Data Processing)
* Streamlit (Dashboard)
* ReportLab (PDF Reports)
* Pandas, Matplotlib

---

## 🔌 Hardware Components (Simulated)

* ESP32
* LED (Theft Alert)
* Buzzer (Optional)
* GPS (Simulated via code)

---

## 🚀 Features

* 📍 Real-time vehicle tracking
* 🚨 Theft detection using geofence
* 🔔 LED/Buzzer alert system
* ☁️ Cloud integration (ThingSpeak)
* 📊 Live dashboard (Streamlit)
* 📄 PDF report generation
* 📁 CSV data logging

---

## 🛠️ How to Run the Project

### 1️⃣ Run IoT Simulation (Wokwi)

* Open Wokwi project
* Click **Start Simulation**
* Verify LED behavior (ON = Theft)

---

### 2️⃣ Verify Cloud (ThingSpeak)

* Open your ThingSpeak channel
* Check fields:

  * Field1 → Latitude
  * Field2 → Longitude
  * Field3 → Distance
  * Field4 → Status

---

### 3️⃣ Run Dashboard

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

Open:
http://localhost:8501

---

### 4️⃣ Generate Report

```bash
python report_generator.py
```

---

## 📊 Output Screenshots

Include these in your repository:

* Wokwi Simulation (ESP32 + LED)
* ThingSpeak Dashboard
* Streamlit Dashboard
* CSV Data
* PDF Report

---

## 📂 Project Structure

```
IoT-Vehicle-Tracking/
│
├── wokwi/
│   ├── diagram.json
│   ├── sketch.ino
│
├── dashboard.py
├── report_generator.py
├── data.csv
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🧪 Sample Output

* Status: SAFE / WARNING / THEFT
* Distance increases when vehicle moves away
* LED turns ON during theft

---

## 🔥 Industry Use Cases

* Fleet tracking (Logistics)
* Ride-sharing apps (Uber, Ola)
* School bus monitoring
* Personal vehicle security

---

## 💡 Future Improvements

* Real GPS module integration
* Mobile app alerts
* SMS/Email notifications
* Engine lock system
* AI-based anomaly detection

---

## 🎯 Resume Line

Built an IoT-based Vehicle Tracking & Theft Prevention System using ESP32, ThingSpeak, and Streamlit with real-time geofencing and alert mechanisms.

---

## 👨‍💻 Author

**Yuva Karthikeswar Dadisetty**

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
