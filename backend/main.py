from fastapi import FastAPI, UploadFile, File
import shutil
from orchestrator import EstateMindSystem

app = FastAPI()

system = EstateMindSystem()


@app.post("/analyze-campaigns")
async def analyze_campaigns(file: UploadFile = File(...)):

    path = f"data/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = system.run(path)

    return result