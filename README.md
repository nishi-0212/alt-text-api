# 🖼️ VisionAlt: Accessibility-Focused Alt Text API

![Python](https://img.shields.io/badge/Python-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-red?logo=pytorch&logoColor=white)
![HuggingFace](https://img.shields.io/badge/HuggingFace-yellow?logo=huggingface&logoColor=white)
![BLIP](https://img.shields.io/badge/BLIP-blueviolet)

**VisionAlt** is a REST API that generates alt text for images using a pretrained **BLIP** vision-language model, to help make web content more accessible.

---

## ✨ Features

- **One simple endpoint**: upload an image, get alt text back as JSON
- **Pretrained model**: `Salesforce/blip-image-captioning-base`, no training needed
- **Tuned generation**: beam search, minimum length and a repetition penalty for fuller descriptions
- **Automatic GPU use** when CUDA is available, otherwise CPU
- **Interactive docs** through Swagger UI

---

## 🧠 How It Works

```
Image upload → FastAPI → Pillow (RGB) → BLIP (PyTorch) → {"alt_text": "..."}
```

---

## 🚀 Run Locally

```bash
git clone https://github.com/nishi-0212/alt-text-api.git
cd alt-text-api
pip install -r requirements.txt python-multipart
uvicorn app:app
```

Open http://127.0.0.1:8000/docs to try it in the browser. The first run downloads the BLIP model.

---

## 🔌 API

| Method | Endpoint | Body | Returns |
|---|---|---|---|
| `POST` | `/generate-alt-text` | `multipart/form-data` with an `image` file | `{"alt_text": "..."}` |

```bash
curl -X POST http://127.0.0.1:8000/generate-alt-text -F "image=@photo.jpg"
```

---

## 🔧 Tech Stack

### 🧩 Languages
![Python](https://img.shields.io/badge/Python-blue?logo=python&logoColor=white)

### ⚙️ Backend
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Uvicorn](https://img.shields.io/badge/Uvicorn-499848)

### 🧠 AI & LLMs
![BLIP](https://img.shields.io/badge/BLIP-blueviolet)
![HuggingFace](https://img.shields.io/badge/HuggingFace-yellow?logo=huggingface&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-red?logo=pytorch&logoColor=white)

### 🧰 Tools & Deployment
![Pillow](https://img.shields.io/badge/Pillow-lightgrey)
