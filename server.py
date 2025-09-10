import os
import json
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": [
  "http://127.0.0.1:5174",
  "http://localhost:5174",
  "http://127.0.0.1:5173",
  "http://localhost:5173",
]}})

@app.route("/api/health", methods=["GET"])
def health():
  return jsonify({"ok": True})

@app.route("/api/generate", methods=["POST"])
def generate():
  if not OPENAI_API_KEY:
    return jsonify({"error": "Missing OPENAI_API_KEY environment variable"}), 500

  try:
    data = request.get_json(force=True)
  except Exception:
    data = {}

  prompt = (data or {}).get("prompt") or "为中国工厂品牌出海生成一段简短的中文营销文案，包含1个标题和3个要点。"
  language = (data or {}).get("lang") or "zh"

  system_prompt = "你是资深出海营销文案助手，输出简洁、有行动号召力的内容。"
  if language == "en":
    system_prompt = "You are a senior copywriter for cross-border marketing. Write concise, conversion-driven content in English."
  elif language == "ru":
    system_prompt = "Вы опытный копирайтер по международному маркетингу. Пишите максимально кратко и убедительно на русском языке."

  try:
    resp = requests.post(
      "https://api.openai.com/v1/chat/completions",
      headers={
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
      },
      data=json.dumps({
        "model": OPENAI_MODEL,
        "messages": [
          {"role": "system", "content": system_prompt},
          {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 300
      }),
      timeout=30,
    )
    resp.raise_for_status()
    j = resp.json()
    content = j.get("choices", [{}])[0].get("message", {}).get("content", "")
    return jsonify({"ok": True, "content": content})
  except requests.HTTPError as e:
    try:
      return jsonify({"error": resp.json()}), 500
    except Exception:
      return jsonify({"error": str(e)}), 500
  except Exception as e:
    return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
  port = int(os.getenv("PORT", "5321"))
  app.run(host="127.0.0.1", port=port) 