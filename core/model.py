import torch
from diffusers import StableDiffusionImg2ImgPipeline, DPMSolverMultistepScheduler

pipe = None

def load_model():
    global pipe

    if pipe is None:
        pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16,
            safety_checker=None
        )

        pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)

        pipe = pipe.to("cuda")
        pipe.enable_attention_slicing()
        pipe.vae.enable_slicing()

    return pipe