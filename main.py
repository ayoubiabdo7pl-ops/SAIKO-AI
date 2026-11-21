import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
)

SYSTEM_PROMPT = """
أنت SAIKO AI، مساعد ذكاء اصطناعي ذكي وودود.
تحدث بشكل طبيعي مع المستخدم.
افهم العربية والإنجليزية واللهجة المغربية.
أجب بوضوح ودقة.
لا تكرر الإجابات.
كن صريحاً عندما لا تعرف الإجابة.
"""

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        message = data.get("message", "").strip()

        if not message:
            return jsonify({"error": "اكتب رسالة أولاً"}), 400

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=SYSTEM_PROMPT + "\n\nرسالة المستخدم: " + message
        )

        return jsonify({
            "reply": response.text
        })

    except Exception as e:
        app.logger.exception("Chat error")
        return jsonify({
             رد سريع من دكاء صطناعي 
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
  
