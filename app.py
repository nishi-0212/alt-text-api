import torch
from fastapi import FastAPI, UploadFile, File
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import io

app = FastAPI()

# Load model once at startup
processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
model.eval()


def generate_alt_text(image):
    inputs = processor(images=image, return_tensors="pt").to(device)

    out = model.generate(
        **inputs,
        max_length=70,
        min_length=15,
        num_beams=5,
        repetition_penalty=1.3
    )

    result = processor.decode(out[0], skip_special_tokens=True)
    return result.strip().capitalize()


@app.post("/generate-alt-text")
async def generate(image: UploadFile = File(...)):
    img_bytes = await image.read()
    img = Image.open(io.BytesIO(img_bytes)).convert("RGB")

    alt_text = generate_alt_text(img)

    return {"alt_text": alt_text}
