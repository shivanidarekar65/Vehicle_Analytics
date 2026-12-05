# Real-Time Vehicle Analytics Pipeline

## Project Overview
This project detects, tracks, and monitors vehicles from a traffic video using YOLOv8 and OpenCV. It stores vehicle records in PostgreSQL and displays analytics through a Streamlit dashboard.

## Features
- Vehicle detection using YOLOv8
- Vehicle tracking with unique IDs
- Vehicle color estimation using HSV
- Vehicle counting using line crossing
- PostgreSQL database integration
- Streamlit dashboard with total count, color breakdown, and recent records

## Technologies Used
- Python
- OpenCV
- YOLOv8
- PostgreSQL
- Streamlit
- Pandas
- Psycopg

## Project Structure
- `vs_main.py` – Vehicle detection, tracking, and counting
- `db_connection.py` – Database connection
- `dashboard.py` – Analytics dashboard
- `yolov8n.pt` – YOLOv8 model

## Setup and Execution

Install dependencies:

```bash
pip install ultralytics opencv-python "psycopg[binary]" streamlit pandas


## Database Setup

1. Install PostgreSQL.
2. Create a database named `vehicle_analytics`.
3. Create the `vehicle_data` table.
4. Update the PostgreSQL username and password in `db_connection.py` and `dashboard.py` according to your local configuration.

## Run the Project

Run the vehicle detection and tracking system:

```bash
python vs_main.py
```

Run the Streamlit dashboard:

```bash
python -m streamlit run dashboard.py
```

## Hardware and Implementation Note

This project was implemented using OpenCV and YOLOv8 for vehicle detection and tracking.

NVIDIA DeepStream and MediaMTX were not integrated due to hardware limitations. The project uses an OpenCV-based alternative implementation.

## Input Video

The traffic video used for testing is available locally and is not included in this repository because of its large file size.

## Author

Shivani Darekar
