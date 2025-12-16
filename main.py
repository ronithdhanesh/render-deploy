import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()


@app.get('/msg')
def get_msg():
    return {"msg": "hello from roniths server"}


if __name__ == "__main__":
    # Host must be 0.0.0.0 to accept connections from outside the container
    uvicorn.run(app, host="0.0.0.0", port=8000)