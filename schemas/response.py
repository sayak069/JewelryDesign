from pydantic import BaseModel
from typing import List

class GenerateResponse(BaseModel):
    input_image: str
    generated_images: List[str]