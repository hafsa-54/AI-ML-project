# 🚗 Driver Drowsiness Detection & Alert System

An AI-based driver safety project developed using Python and Face++ API to detect driver drowsiness through facial landmark analysis and generate audio alerts.

## 📌 Project Overview

Driver fatigue and drowsiness can contribute to road accidents. This project aims to improve driver safety by monitoring facial features and eye movements through a camera.

Using the Face++ API, the system analyzes the driver's facial landmarks and evaluates eye-related measurements against predefined thresholds.

If the driver's eyes remain below the specified threshold for a certain duration (e.g., 2–5 seconds), the system triggers an audio alarm to alert the driver.

## ✨ Key Features

- **Face Detection:** Detects the driver's face using Face++ API.
- **Facial Landmark Analysis:** Identifies facial landmarks to monitor eye movements.
- **Eye Threshold Monitoring:** Uses predefined thresholds to identify signs of drowsiness.
- **Duration-Based Detection:** Checks how long the driver's eyes remain below the defined threshold.
- **Audio Alert:** Triggers an alarm when drowsiness is detected.
- **Driver Safety:** Designed to help reduce the risk of accidents caused by driver fatigue.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Face++ API** – Facial detection and landmark analysis.

## ⚙️ How It Works

1. A camera captures the driver's face.
2. Python processes the captured input and sends it to the Face++ API.
3. Face++ analyzes the face and returns facial landmark information.
4. The Python code evaluates eye-related landmarks using predefined thresholds.
5. If the detected condition continues beyond the specified duration, an audio alarm is triggered.
6. The alarm alerts the driver to regain attention.

## 📂 Project Structure

```text
AI_PR/
│
├── prac.py
├── video.mp4
├── mixkit-alert-alarm-1005.wav
├── .gitignore
└── README.md
```

## 🔐 API Configuration

This project requires Face++ API credentials.

For security:
- Store API Key and API Secret in a local `.env` file.
- Never upload API credentials to GitHub.
- Keep sensitive information private.

## 🎯 Project Objective

The main objective is to develop a driver-monitoring solution that identifies possible signs of drowsiness and generates timely alerts.

This project demonstrates practical implementation of Python programming, API integration, and AI-based facial analysis for a real-world safety application.

## 👩‍💻 Author

**Hafsa**

Artificial Intelligence Student

Interested in Artificial Intelligence, Machine Learning, and developing practical AI solutions.

---

⭐ Thank you for visiting this repository!

