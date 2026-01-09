import uvicorn
import numpy as np
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image
import io

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model
MODEL_PATH = "skin_cancer_cnn.h5"
model = load_model(MODEL_PATH)

def preprocess_image(file):
    img = Image.open(io.BytesIO(file)).convert("RGB")
    img = img.resize((224, 224))
    img_arr = image.img_to_array(img)
    img_arr = np.expand_dims(img_arr, axis=0)
    img_arr = img_arr / 255.0
    return img_arr

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    contents = await file.read()
    img = preprocess_image(contents)

    # Model prediction
    pred = model.predict(img)[0][0]
    confidence = float(pred) * 100 if pred > 0.5 else float(1 - pred) * 100

    # Convert output logic
    if pred > 0.5:
        diagnosis = "Malignant"
        class_name = "Skin Cancer Detected"
    else:
        diagnosis = "Benign"
        class_name = "Non-Cancerous Lesion"

    return {
        "class": class_name,
        "diagnosis": diagnosis,
        "confidence": f"{confidence:.2f}%"
    }

@app.get("/")
def home():
    return {"message": "Skin Cancer API Running"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)






