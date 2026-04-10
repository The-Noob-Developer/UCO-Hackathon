from fastapi import FastAPI, File, UploadFile
from audio_utils import extract_features
from model import predict

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Audio Forensics API running"}

@app.post("/analyze-chunk")
async def analyze_chunk(file: UploadFile = File(...)):
    audio_bytes = await file.read()

    features = extract_features(audio_bytes)
    label, score = predict(features)

    return {
        "prediction": label,
        "risk_score": score,
        "status": "HIGH_RISK" if label == "synthetic" else "LOW_RISK"
    }