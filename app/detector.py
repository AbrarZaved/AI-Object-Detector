import uuid
from PIL import Image
from ultralytics import YOLO

# Loading the YOLOv8n model once
model = YOLO("yolov8n.pt")

def preprocess(image_path):
    # checking RGB status
    image = Image.open(image_path)
    if image.mode != "RGB":
        image = image.convert("RGB")
        image.save(image_path)
    return image_path

def detect(image_path, confidence):
    # prerocessing the image
    processed_image = preprocess(image_path)

    # inference with YOLOv8n
    results = model(
        processed_image,
        conf=confidence
    )

    # saving the annotated image to a unique path
    output_path = f"app/static/outputs/{uuid.uuid4()}.jpg"
    results[0].save(filename=output_path)

    # extracting the class label and confidence for each detected box
    detections = []
    for box in results[0].boxes:
        detections.append({
            "class": model.names[int(box.cls)],
            "confidence": float(box.conf)
        })

    return output_path, detections