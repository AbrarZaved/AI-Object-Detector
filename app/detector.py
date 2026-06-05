import uuid
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect(image_path, confidence):
    results = model(
        image_path,
        conf=confidence
    )

    output_path = f"app/static/outputs/{uuid.uuid4()}.jpg"

    results[0].save(filename=output_path)

    return output_path