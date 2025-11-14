from flask import Flask, request, jsonify
from model import get_initial_analysis, get_empathetic_reply, provide_assistance

app = Flask(_name_)

@app.route("/analyze", methods=["POST"])
def analyze_text():
    data = request.get_json()
    text = data.get("text", "")
    
    if not text:
        return jsonify({"error": "No text provided"}), 400
    
    analysis = get_initial_analysis(text)
    emotion = analysis['emotion']
    confidence = analysis['confidence']
    suggestion = provide_assistance(emotion)
    
    return jsonify({
        "emotion": emotion,
        "confidence": confidence,
        "suggestion": suggestion
    })

if _name_ == "_main_":
    app.run(debug=True, port=5000)