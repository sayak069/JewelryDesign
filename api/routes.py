from fastapi import APIRouter, UploadFile, File, Depends, Request
from schemas.request import GenerateParams, parse_form
from schemas.response import GenerateResponse
from services.generator import generate_images

router = APIRouter()


@router.get("/")
def welcome():
    return {"Message": "welcome to website"}


@router.post("/generate", response_model=GenerateResponse)
async def generate(
    request: Request,
    file: UploadFile = File(...),
    params: GenerateParams = Depends(parse_form),
):
    pipe = request.app.state.pipe
    return await generate_images(file, params, pipe)
