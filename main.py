from fastapi import FastAPI
from contextlib import asynccontextmanager
from api.routes import router
from core.model import load_model
import cloudinary_config


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pipe = load_model()
    print("\nCloudinary + Model Loaded Successfully\n")
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router)
