from ultralytics import YOLO

model = YOLO("yolov8n.pt")

def detect(image_path):
    results = model(
    image_path,
    conf=0.4
)

    output_path = f"app/static/outputs/result.jpg"

    results[0].save(filename=output_path)

    return output_path