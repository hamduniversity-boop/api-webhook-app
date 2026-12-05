
from fastapi import FastAPI, Request

app = FastAPI(title="API Webhook App")

@app.get("/")
def home():
    return {
        "message": "API is running successfully!"
    }

@app.get("/hello")
def hello():
    return {
        "message": "Hello from Hamd University!"
    }

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()

    return {
        "status": "success",
        "received_data": data
}
