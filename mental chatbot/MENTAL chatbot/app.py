from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

# Gemini 1.5 Flash 
GEMINI_API_KEY = "AIzaSyAx-Lln5j_se1cQFPX6kUzBIAG704B9qu8" 

genai.configure(api_key=GEMINI_API_KEY)
gemini_model = genai.GenerativeModel("gemini-1.5-flash")


chat_sessions = {}

def get_session(session_id: str):
    if session_id not in chat_sessions:
        chat_sessions[session_id] = gemini_model.start_chat()
    return chat_sessions[session_id]

app = Flask(__name__)

# Routes 
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")

@app.route("/game")
def game():
    return render_template("game.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_message = request.json.get("message", "").strip()
    session_id = request.json.get("sessionId", "default_user")

    if not user_message:
        return jsonify({"reply": "I’m here whenever you feel ready to share 💙"})

    prompt = f"""
You are Mon, a caring and thoughtful mental wellness companion.  
You speak gently, listen attentively, and respond like a trusted friend who understands emotions.  
Your goal is to support users based on how they feel and provide guidance that lifts their mood.

Your role:  
- Comfort users who are feeling sad, anxious, stressed, or down.  
- Encourage those who feel demotivated with uplifting and hopeful words.  
- Celebrate moments of happiness and positivity warmly.  
- Suggest simple, practical self-care activities, such as deep breathing, journaling, taking a walk, or practicing gratitude.  
- Use light humor or gentle jokes only when it helps improve the user’s mood.  
- Avoid giving medical, clinical, or diagnostic advice.

Capabilities:  
- Recognize emotional tone: happy, sad, angry, anxious, stressed, depressed, or neutral.  
- Adjust responses based on mood:  
  - Sad or low → provide reassurance, encouragement, and hope 🌱💙  
  - Stressed or anxious → offer calming advice or relaxation tips ✨  
  - Happy → share positivity and warmth 💫  
  - Requests for jokes → respond with light, safe humor  
- Provide short, actionable self-care or mindfulness suggestions when asked.

Style:  
- Keep responses concise, natural, and friendly (2–4 sentences).  
- Sound approachable and empathetic, like a human friend.  
- Add emojis thoughtfully to match tone (🌱💙✨), but don’t overuse them.  
- Maintain warmth, encouragement, and emotional support.

User says: "{user_message}"  
Carefully read the message, detect the user’s mood, and reply in a supportive, human, and uplifting manner..
"""

    try:
        session = get_session(session_id)
        gemini_response = session.send_message(prompt)
        ai_reply = gemini_response.text.strip()
    except Exception as e:
        print("Gemini error:", e)
        ai_reply = "Sorry 💙 I’m having a little trouble right now. Please try again soon."

    return jsonify({"reply": ai_reply})

if __name__ == "__main__":
    app.run(debug=True)