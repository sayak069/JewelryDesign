from pydantic import BaseModel, Field, ValidationError
from fastapi import Form
from fastapi.exceptions import RequestValidationError


class GenerateParams(BaseModel):
    caption: str = Field(..., min_length=3)
    variations: int = Field(5, ge=1, le=10)
    strength: float = Field(0.65, ge=0.1, le=1.0)


def parse_form(
    caption: str = Form(...),
    variations: int = Form(5),
    strength: float = Form(0.65),
):
    try:
        return GenerateParams(
            caption=caption,
            variations=variations,
            strength=strength,
        )
    except ValidationError as e:
        raise RequestValidationError(e.errors())
