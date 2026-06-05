# import necessary libraries from FastAPI and Python standard library
from fastapi import FastAPI, Form, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
from .detector import detect

app = FastAPI()

# serving static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# pointing Jinja2 to the templates directory
templates = Jinja2Templates(directory="app/templates")



# defining the home route to serve the main page
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")


@app.post("/detect")
async def detect_objects(
    file: UploadFile = File(...),
    confidence: float = Form(0.5)
):
    """
    This endpoint handles the file upload and  object detection.
    It accepts an image file then saves it after that we call the detect function which imported from detector 
    module to perform object detection and return the results as a JSON response.
    """

    upload_path = f"app/uploads/{file.filename}"

    with open(upload_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result_image, detections = detect(upload_path, confidence)

    return {
        "success": True,
        "image": result_image.replace("app/", ""),
        "detections": detections
    }