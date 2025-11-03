from fastapi import FastAPI
from pydantic import BaseModel
from model import predict_sentiment
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Sentiment Analysis API",
    description="API untuk analisis sentimen teks bahasa Indonesia",
    version="1.0.0"
)

# Middleware biar bisa diakses dari frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TextRequest(BaseModel):
    text: str

@app.get("/")
def read_root():
    return {
        "status": "ok",
        "message": "Server berjalan dengan baik",
        "endpoints": {
            "/": "Endpoint ini (informasi API)",
            "/predict": "POST - Analisis sentimen teks"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/predict")
def predict(req: TextRequest):
    label, score = predict_sentiment(req.text)
    return {"label": label, "score": score}
