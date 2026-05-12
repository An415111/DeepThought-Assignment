from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Flask app
app = Flask(__name__)
CORS(app)

# Validate evidence function
def validate_evidence(transcript, evidence_list):

    valid = []

    for evidence in evidence_list:

        if evidence.lower() in transcript.lower():
            valid.append(evidence)

    return valid


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.json

    transcript = data.get("transcript", "")

    # Empty transcript check
    if not transcript:

        return jsonify({
            "error": "Transcript required"
        }), 400

    # Prompt
    prompt = f"""
You are a strict evaluator.

RULES:
1. Use ONLY transcript information
2. Do NOT hallucinate
3. Do NOT assume anything
4. Return ONLY valid JSON
5. If evidence missing, write 'Insufficient evidence'

JSON FORMAT:

{{
  "score": 7,
  "strengths": [],
  "weaknesses": [],
  "evidence": [],
  "confidence": 0.92
}}

Transcript:
{transcript}
"""

    try:

        # AI response
        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0
        )

        # Raw response
        raw = response.choices[0].message.content.strip()

        # Remove markdown formatting
        raw = raw.replace("```json", "")
        raw = raw.replace("```", "")

        # Convert JSON string to Python dict
        result = json.loads(raw)

        # Convert score/confidence safely
        score = int(result["score"])
        confidence = float(result["confidence"])

        result["score"] = score
        result["confidence"] = confidence

        # Score validation
        if score < 0 or score > 10:

            return jsonify({
                "error": "Invalid score generated"
            }), 500

        # Evidence validation
        valid_evidence = validate_evidence(
            transcript,
            result["evidence"]
        )

        result["validated_evidence"] = valid_evidence

        # Hallucination warning
        if len(valid_evidence) != len(result["evidence"]):

            result["warning"] = (
                "Some evidence not found in transcript"
            )

        return jsonify(result)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)