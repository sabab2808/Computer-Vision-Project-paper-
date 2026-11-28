"""
LFW Face Verification Demo (Gradio)
-----------------------------------
Standalone version of the notebook demo (cells 49, 112, 113 of notebook/computervision.ipynb).
Pipeline: InsightFace buffalo_l (SCRFD detection + 5-point alignment + ArcFace 512-d embedding)
          -> cosine similarity -> MATCH / NO MATCH at a fixed threshold.

Run:  python demo/app.py
NOTE: the threshold (median of the 10 LFW fold thresholds) is a practical demo value,
      NOT an independently validated deployment threshold. Not production-ready.
"""
import json
import os

import cv2
import gradio as gr
import numpy as np
from insightface.app import FaceAnalysis

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "lfw_demo_config.json")) as f:
    DEMO_THRESHOLD = json.load(f)["decision_threshold"]  # 0.1424218863...

# CPU-only ONNX Runtime, as in the reported experiments
app = FaceAnalysis(name="buffalo_l", providers=["CPUExecutionProvider"])
app.prepare(ctx_id=-1, det_size=(640, 640))


def extract_embedding(image):
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)  # Gradio supplies RGB
    faces = app.get(image)
    if len(faces) == 0:
        return None, "No face detected."
    if len(faces) > 1:
        return None, f"Multiple faces detected ({len(faces)}). Please upload an image containing one face."
    emb = np.asarray(faces[0].normed_embedding, dtype=np.float32)
    norm = np.linalg.norm(emb)
    if norm == 0 or not np.isfinite(norm):
        return None, "Invalid face embedding."
    return emb / norm, "Face detected successfully."


def verify_faces(image1, image2):
    if image1 is None or image2 is None:
        return "Please upload both images.", None, None
    e1, s1 = extract_embedding(image1)
    e2, s2 = extract_embedding(image2)
    if e1 is None or e2 is None:
        return f"Image 1: {s1}\nImage 2: {s2}", s1, s2
    sim = float(np.dot(e1, e2))
    pred = "MATCH" if sim >= DEMO_THRESHOLD else "NO MATCH"
    return (f"Prediction: {pred}\nCosine Similarity: {sim:.6f}\n"
            f"Decision Threshold: {DEMO_THRESHOLD:.6f}"), s1, s2


with gr.Blocks(title="LFW Face Verification System") as demo:
    gr.Markdown("# LFW Face Verification System\n### ArcFace-Based Face Identity Verification\n\n"
                "Upload two face images to determine whether they belong to the same person.")
    with gr.Row():
        image1 = gr.Image(label="Upload First Face", type="numpy")
        image2 = gr.Image(label="Upload Second Face", type="numpy")
    btn = gr.Button("Verify Faces", variant="primary")
    result = gr.Textbox(label="Verification Result", lines=4)
    with gr.Row():
        status1 = gr.Textbox(label="Image 1 Detection Status")
        status2 = gr.Textbox(label="Image 2 Detection Status")
    btn.click(fn=verify_faces, inputs=[image1, image2], outputs=[result, status1, status2])

if __name__ == "__main__":
    demo.launch()
