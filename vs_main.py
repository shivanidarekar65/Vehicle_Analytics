
import cv2
import psycopg
from ultralytics import YOLO
import numpy as np
from db_connection import get_connection

model = YOLO("yolov8n.pt")
conn = get_connection()
cursor = conn.cursor()

print("Database Connected Successfully!")


def detect_color(crop):

    h_img, w_img = crop.shape[:2]

    y1 = int(h_img * 0.25)
    y2 = int(h_img * 0.75)
    x1 = int(w_img * 0.20)
    x2 = int(w_img * 0.80)

    center = crop[y1:y2, x1:x2]

    if center.size == 0:
        return "Unknown"

    hsv = cv2.cvtColor(center, cv2.COLOR_BGR2HSV)

    h = np.median(hsv[:, :, 0])
    s = np.median(hsv[:, :, 1])
    v = np.median(hsv[:, :, 2])

    if v < 45:
        return "Black"
    elif s < 35 and v > 180:
        return "White"
    elif s < 35:
        return "Grey"
    elif 5 <= h <= 25 and s > 50 and 40 < v < 170:
        return "Brown"
    elif h < 10 or h > 170:
        return "Red"
    elif h < 25:
        return "Orange"
    elif h < 35:
        return "Yellow"
    elif h < 85:
        return "Green"
    elif h < 130:
        return "Blue"
    else:
        return "Purple"
vehicle_positions = {}
counted_ids = set()
total_count = 0

video = cv2.VideoCapture("traffic.mp4")

while video.isOpened():

    ret, frame = video.read()

    if not ret:
        break

    frame = cv2.resize(frame, (960, 540))

    results = model.track(
        frame,
        persist=True,
        classes=[2, 3, 5, 7],
        conf=0.4,
        imgsz=640
    )

    result = results[0]
    annotated_frame = result.plot()

    line_y = 410

    cv2.line(
        annotated_frame,
        (0, line_y),
        (960, line_y),
        (0, 0, 255),
        3
    )

    if result.boxes is not None:

        for box in result.boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            vehicle_id = int(box.id[0]) if box.id is not None else 0

            crop = frame[y1:y2, x1:x2]

            
            if crop.size > 0:

                color = detect_color(crop)

                center_y = (y1 + y2) // 2
                print("Vehicle Center:", center_y)

                if vehicle_id not in vehicle_positions:
                    vehicle_positions[vehicle_id] = center_y

                previous_y = vehicle_positions[vehicle_id]

                if previous_y < line_y and center_y >= line_y:
                    if vehicle_id not in counted_ids:
                        total_count += 1
                        counted_ids.add(vehicle_id)

                        cursor.execute(
                            """
                            INSERT INTO public.vehicle_data
                            (vehicle_id, color, timestamp, direction)
                            VALUES (%s, %s, CURRENT_TIMESTAMP, %s)
                            """,
                            (vehicle_id, color, "Down")
                        )

                        conn.commit()

                        print("Vehicle Record Saved:", vehicle_id, color)

                vehicle_positions[vehicle_id] = center_y

                cv2.putText(
                    annotated_frame,
                    f"ID:{vehicle_id} {color}",
                    (x1, max(y1 - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )
    cv2.putText(
        annotated_frame,
        f"Total Vehicles: {total_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    cv2.imshow("Vehicle Color Detection", annotated_frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video.release()
cv2.destroyAllWindows()
cursor.close()
conn.close()
