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
