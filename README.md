# CallShield AI - Stop Fake Calls Before They Reach You

AI wey dey answer your call first, detect fake / scam call, block am, and send you WhatsApp alert.

## Problem
Millions of people, especially older people (oyibo), lose billions every year to fake calls.
Scammer go call, pretend say:
- "I be from your bank, give me your OTP"
- "I be your grandson, I dey jail, send money"
- "Your package don stuck, pay fee"
- "You win lottery, pay tax first"

Many people no fit know if call na real or fake.

## Solution
CallShield AI dey answer call BEFORE e reach you:
1. Twilio pick call first
2. AI ask caller: Who are you? Why you dey call?
3. AI check for scam signs in real-time
4. If na SAFE, AI connect call to you
5. If na FAKE, AI block am + send you WhatsApp alert

## How It Detects Fake
- OTP / PIN / Password Request = 100% SCAM. Real bank never ask.
- Pressure Tactics: "Send money NOW or account go close" = Scam sign
- Caller ID Mismatch: Number say USA, voice / background say call center
- Known Scam Scripts: Fake bank, fake grandson, fake lottery, fake delivery
- Story No Match: Caller say "I be your son John" but your son na David

## Features
- Voice AI: Answer call, interrogate caller like human
- Real-Time Scam Score: 0-100, if score high, block
- WhatsApp Alert: Send owner immediate alert after blocked call
- Multilingual: English, French, German, Chinese, Pidgin, Igbo, Yoruba, Hausa
- Safe Call Transfer: If call safe, transfer to owner

## Example
Scammer: "Hello, I be from your bank, give me OTP to unlock account"
CallShield: "Banks never ask for OTP. This call is flagged as SCAM."
-> Blocked + WhatsApp sent to owner: "We block one fake bank call. E ask for OTP."

## Tech Stack
Python (Flask), Twilio Voice + Twilio Conversation Relay, OpenAI, WhatsApp Cloud API

## How To Test Demo
1. Call Twilio number
2. Pretend you be scammer: "Give me OTP"
3. AI go flag am, block am, send WhatsApp alert
4. Call again as real person: "I be Dr. Smith, I want to confirm appointment"
5. AI go allow am

Built for: Twilio Voice AI Hackathon
