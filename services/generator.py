from PIL import Image
import os, uuid, torch
import cloudinary.uploader
import io


async def generate_images(file, params, pipe):
    import cloudinary.uploader
    import io

    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB").resize((512, 512))

    prompt = (
        params.caption
        + ", ultra realistic, 4k, studio lighting, detailed jewelry, high quality"
    )

    # Upload input image
    input_upload = cloudinary.uploader.upload(contents, folder="inputs")
    input_url = input_upload["secure_url"]

    results = []

    for _ in range(params.variations):
        with torch.inference_mode():
            with torch.autocast("cuda"):
                output = pipe(
                    prompt=prompt,
                    image=image,
                    strength=params.strength,
                    guidance_scale=7.5,
                    num_inference_steps=25,
                ).images[0]

        buffer = io.BytesIO()
        output.save(buffer, format="PNG")
        buffer.seek(0)

        upload_result = cloudinary.uploader.upload(buffer, folder="generated_designs")

        results.append(upload_result["secure_url"])

    return {"input_image": input_url, "generated_images": results}
