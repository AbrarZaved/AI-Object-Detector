# AI Object Detection Web Application

An AI-powered web application built with **FastAPI** and **YOLOv8n** that allows users to upload images, adjust detection confidence thresholds, and visualize detected objects with bounding boxes and labels.

🔗 **Live Demo:** [AI-Object-Detector](https://dart-identify-unkempt.ngrok-free.dev/)

---

## Features

- Upload images through a modern web interface
- Real-time object detection using YOLOv8n
- Adjustable confidence threshold
- Side-by-side comparison of original and detected images
- Download annotated detection results
- AJAX-based detection without page reload
- Dockerized deployment
- RESTful backend built with FastAPI

---

## Technology Stack

### Backend
- FastAPI
- Python 3.12
- Uvicorn

### AI / Computer Vision
- YOLOv8n
- Ultralytics
- PyTorch

### Frontend
- HTML5
- CSS3
- JavaScript (Fetch API)

### Deployment
- Docker
- Docker Compose

---

## Project Structure

```text
ai-object-detector/
│
├── app/
│   ├── main.py
│   ├── detector.py
│   │
│   ├── uploads/
│   │
│   ├── static/
│   │   └── outputs/
│   │
│   └── templates/
│       └── index.html
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```

---

## System Architecture

```text
User Uploads Image
        │
        ▼
 FastAPI Endpoint
        │
        ▼
 Image Preprocessing
        │
        ▼
 YOLOv8n Inference
        │
        ▼
 Post Processing
        │
        ▼
 Output Generation
        │
        ▼
 Annotated Image Returned
```

---

## Machine Learning Pipeline

### 1. Model Loading

The pretrained YOLOv8n model is loaded once during application startup.

```python
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
```

Purpose:
- Avoid repeated model loading
- Improve inference speed
- Reduce resource consumption

---

### 2. Preprocessing

Before inference, uploaded images undergo preprocessing:

- Image loading
- RGB conversion
- Input validation
- Automatic resizing and normalization by YOLO

Example:

```python
from PIL import Image

image = Image.open(image_path)

if image.mode != "RGB":
    image = image.convert("RGB")
```

Purpose:
- Ensure compatibility with YOLOv8
- Standardize input format

---

### 3. Inference

The preprocessed image is passed through the YOLOv8n model.

```python
results = model(
    image_path,
    conf=confidence
)
```

The model performs:

- Feature extraction
- Object classification
- Bounding box prediction

Purpose:
- Detect objects present in the image
- Generate confidence scores and coordinates

---

### 4. Post Processing

YOLO automatically performs:

- Confidence threshold filtering
- Non-Maximum Suppression (NMS)

Additional extraction:

```python
for box in results[0].boxes:
    ...
```

Purpose:
- Remove duplicate detections
- Filter low-confidence predictions
- Structure prediction data

---

### 5. Output Generation

The final annotated image is generated with:

```python
results[0].save(filename=output_path)
```

Output includes:

- Bounding boxes
- Class labels
- Confidence scores

Purpose:
- Provide visual detection results to the user

---

## API Endpoints

### GET /

Returns the web interface.

Response:

```text
HTML Page
```

---

### POST /detect

Performs object detection on uploaded images.

Request:

```multipart
file: image
confidence: float
```

Response:

```json
{
    "success": true,
    "image": "static/outputs/<uuid>.jpg",
    "detections": [
        {"class": "person", "confidence": 0.91},
        {"class": "car", "confidence": 0.78}
    ]
}
```

---

## Installation

### Clone Repository

```bash
git clone <repository-url>

cd ai-object-detector
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Linux/macOS:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run Application

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8050
```

---

## Docker Deployment

### Build Container

```bash
docker compose build
```

### Run Container

```bash
docker compose up -d
```

### View Logs

```bash
docker compose logs -f
```

### Stop Container

```bash
docker compose down
```

---

## Performance Considerations

### Current Model

YOLOv8n

Advantages:

- Lightweight
- Fast inference
- Suitable for CPU deployment
- Low memory footprint

Limitations:

- Lower accuracy compared to larger YOLO variants
- Reduced performance on very small objects

---

## Future Improvements

- GPU acceleration support
- Batch image processing
- Video object detection
- Detection history
- Object counting analytics
- Custom-trained YOLO models
- User authentication
- Cloud storage integration

---

## Challenges Encountered

### Model Initialization

Loading the model on every request caused unnecessary delays.

Solution:

- Load the model once during application startup.

### Browser Image Caching

Detected images were cached by browsers.

Solution:

- Generate unique filenames using UUIDs.

### Confidence Threshold Updates

Users needed to re-upload images when changing confidence values.

Solution:

- Implement asynchronous detection using AJAX.

---

## Limitations

- Uses a pretrained YOLOv8n model
- Single-image inference only
- No custom dataset training
- CPU inference may be slower on large images
- Detection accuracy depends on model training data

---

## Screenshots

### Upload Interface

![Upload Interface](https://i.ibb.co.com/TxJy4kc3/Screenshot-from-2026-06-05-11-24-08.png)

### Detection Results

![Detection Results 1](https://i.ibb.co.com/XrMz4ymQ/Screenshot-from-2026-06-05-11-24-16.png)

![Detection Results 2](https://i.ibb.co.com/FkQh2r17/Screenshot-from-2026-06-05-11-24-24.png)

### Docker Deployment

![Docker Deployment 1](https://i.ibb.co.com/LhpzHcTQ/Screenshot-from-2026-06-05-11-38-57.png)

![Docker Deployment 2](https://i.ibb.co.com/WhHKgtW/Screenshot-from-2026-06-05-11-50-59.png)

---

## Author

**Abrar Javed Sorafi**

Backend Developer | Python | FastAPI | Django | Computer Vision

---

## License

This project is developed as part of a technical assessment and educational demonstration.