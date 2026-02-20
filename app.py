from dotenv import load_dotenv
import os

load_dotenv()  # ✅ load env FIRST

from flask import Flask, render_template, request, jsonify
from rag_engine import generate_response
from services.memory_service import load_memory, save_memory
from services.task_service import add_task

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "super-secret-key-brain")


# Session configuration for client-side cookie handling


@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(force=True)

        message = data.get("message", "")
        personality = data.get("personality", "smarty")

        brain = load_memory()
        context = str(brain["history"][-10:])

        reply = generate_response(personality, context, message)

        brain["history"].append({"q": message, "a": reply})
        save_memory(brain)

        return jsonify({"reply": reply})

    except Exception as e:
        print("CHAT FAILURE:", e)
        return jsonify({"reply": f"(Server error: {str(e)})"})


if __name__ == "__main__":
    app.run(debug=True)