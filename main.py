from fastapi import FastAPI, HTTPException, UploadFile, File, status
from pathlib import Path
from shutil import copyfileobj
from fastapi.staticfiles import StaticFiles

# Contsant for safety check
# Expand this list to include any image type you want to support
ALLOWED_IMAGE_TYPES = [
    "image/jpeg",       # Covers .jpg and .jpeg
    "image/png",        # Covers .png
    "image/webp",       # Covers .webp
    "image/gif",        # Covers .gif
    "image/svg+xml"     # Covers .svg (optional, vector images)
]
MAX_SIZE = 5 * 1024 * 1024  # 5 MB
TEMP_DIR = Path("temp")
TEMP_DIR.mkdir(parents=True, exist_ok=True)  # Create the temp directory if it doesn't exist

app = FastAPI()
app.mount("/images", StaticFiles(directory="temp"), name="images")


@app.get("/")
def read_root():
    return {"message": "Use POST /upload to upload an image file."}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Check content type    
    if file.content_type not in ALLOWED_IMAGE_TYPES:
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail="Unsupported file type. Only JPEG, PNG, and GIF are allowed.")
    # Check file size
    if file.size > MAX_SIZE:
        raise HTTPException(status_code=status.HTTP_413_CONTENT_TOO_LARGE, detail="File too large. Maximum size is 5 MB.")
    # Save the uploaded file to a temporary location
    temp_file_path = TEMP_DIR / file.filename
    with temp_file_path.open("wb") as buffer:
        copyfileobj(file.file, buffer)
    return {
            "filename": file.filename,
            "url": f"/images/{file.filename}"
        }


