from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Load scam patterns
with open('scam_patterns.json') as f:
    data = json.load(f)

SCAM_PATTERNS = data['scam_patterns']

def check_call(message):
    msg = message.lower()
    max_score = 0
    detected_type = "Unknown"
    
    # Rule 1: OTP / PIN request = 100% scam
    if any(word in msg for word in ["otp", "one time password", "verification code", "give me your pin", "give me your password"]):
        return {
            "verdict": "BLOCK",
            "risk_score": 100,
            "reason": "Caller asked for OTP / PIN / Password. Real banks never ask for this.",
            "scam_type": "Bank OTP Scam"
        }
    
    # Rule 2: Check other scam patterns
    for pattern in SCAM_PATTERNS:
        matches = 0
        for keyword in pattern['keywords']:
            if keyword in msg:
                matches += 1
        if matches >= 2:
            if pattern['risk_score'] > max_score:
                max_score = pattern['risk_score']
                detected_type = pattern['type']
    
    if max_score >= 85:
        return {
            "verdict": "BLOCK",
            "risk_score": max_score,
            "reason": f"Matched known scam pattern: {detected_type}",
            "scam_type": detected_type
        }
    
    # Rule 3: Pressure tactics
    if any(word in msg for word in ["send money now", "pay now or", "urgent", "will arrest", "account will close"]):
        return {
            "verdict": "SUSPICIOUS",
            "risk_score": 70,
            "reason": "Caller is using pressure tactics",
            "scam_type": "Pressure Tactics"
        }
    
    return {
        "verdict": "ALLOW",
        "risk_score": 10,
        "reason": "No scam signals detected. Call looks safe.",
        "scam_type": "None"
    }

@app.route('/')
def home():
    return "CallShield AI is running - Twilio Voice AI Hackathon"

@app.route('/webhook', methods=['POST'])
def webhook():
    # Twilio will send caller message here
    caller_message = request.json.get('message', '')
    result = check_call(caller_message)
    
    if result['verdict'] == "BLOCK":
        whatsapp_alert = f"ALERT: We blocked a fake call. Type: {result['scam_type']}. Reason: {result['reason']}. Risk Score: {result['risk_score']}/100"
    elif result['verdict'] == "SUSPICIOUS":
        whatsapp_alert = f"WARNING: Suspicious call detected. Type: {result['scam_type']}. Risk Score: {result['risk_score']}/100"
    else:
        whatsapp_alert = f"SAFE: Call looks safe. Connecting to you."
    
    return jsonify({
        "verdict": result['verdict'],
        "risk_score": result['risk_score'],
        "reason": result['reason'],
        "whatsapp_alert": whatsapp_alert
    })

if __name__ == '__main__':
    app.run(debug=True)
