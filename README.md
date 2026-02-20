# 🖼️ VisionAlt – Accessibility-Focused Image Alt Text Generation API

A FastAPI-based REST service that generates accessibility-focused alt text from images using a pretrained BLIP vision-language transformer model.


![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green?logo=fastapi)
![PyTorch](https://img.shields.io/badge/PyTorch-DeepLearning-red?logo=pytorch)
![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-yellow?logo=huggingface)
![Uvicorn](https://img.shields.io/badge/Uvicorn-ASGI_Server-purple)
![REST API](https://img.shields.io/badge/API-REST-orange)
---

## 🚀 Overview

This project serves a pretrained BLIP (Bootstrapped Language Image Pretraining) model through a FastAPI backend. It enables image-to-text generation via HTTP requests and returns alt text descriptions in JSON format.

The goal is to demonstrate model serving, REST API integration, and GenAI-based accessibility applications.

---

## 🏗 Architecture

Client (Swagger / Frontend)  
→ FastAPI REST Endpoint  
→ BLIP Vision-Language Model (PyTorch)  
→ JSON Response  

---

## 🛠 Tech Stack

- Python
- FastAPI
- Uvicorn (ASGI Server)
- PyTorch
- Hugging Face Transformers
- Pillow

---

## 📡 API Endpoint

### POST `/generate-alt-text`

**Request**
- Content-Type: multipart/form-data
- Image file upload

**Response**
```json
{
  "alt_text": "Generated alt text description"
}

```

## ▶️ Run Locally

```bash
pip install -r requirements.txt
uvicorn app:app
```
