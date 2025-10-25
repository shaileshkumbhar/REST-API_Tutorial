#This tutorial code is to Demo FASTAPI
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Fixed: Added space after comment
# Initialize the FastAPI app
app = FastAPI()

# Define a pydantic model for the response
# This is how FastAPI knows what data to expect and return
class StatusResponse(BaseModel):
    status: str
    message: str

# Fixed: Added space between functions for better readability
# Define the GET endpoint /api/status
# we use "async def" to define an asynchronous function
@app.get("/api/status", response_model=StatusResponse)
async def get_status():
    # FastAPI automatically validates this dictionary against the StatusResponse
    # Fixed: Corrected comment to reference correct class name
    return {
        "status": "up",
        "message": "The FastAPI Tutorial is lightning fast on my computer" 
    }

# Fixed: Added space before main block
if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)