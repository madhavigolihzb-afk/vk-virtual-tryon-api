
from fastapi import FastAPI, UploadFile, File
from PIL import Image
import io

app = FastAPI(title="VK Saree AI Try-On")

@app.get("/")
def home():
    return {
        "message": "Welcome to VK Saree AI Virtual Trial Room",
        "status": "VK API is running"
    }

@app.post("/tryon")
async def tryon(
    person: UploadFile = File(...),
    saree: UploadFile = File(...)
):
    person_image = Image.open(
        io.BytesIO(await person.read())
    ).convert("RGB")

    saree_image = Image.open(
        io.BytesIO(await saree.read())
    ).convert("RGB")

    return {
        "message": "Images received successfully",
        "person_size": person_image.size,
        "saree_size": saree_image.size,
        "status": "Ready for AI engine integration"
    }
