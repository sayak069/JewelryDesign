import cloudinary.uploader


def upload_image_to_cloudinary(file):
    try:
        result = cloudinary.uploader.upload(
            file.file,
            folder="fastapi_uploads",  # optional folder
            resource_type="image",
        )

        return {"url": result["secure_url"], "public_id": result["public_id"]}

    except Exception as e:
        raise Exception(f"Cloudinary upload failed: {str(e)}")


def delete_image_from_cloudinary(public_id: str):
    return cloudinary.uploader.destroy(public_id)
