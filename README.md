
# CallShield AI - Stop Fake Calls Before They Reach You

AI that answers your call first, detects scam / fake calls, blocks them, and sends you a WhatsApp alert.

## Problem
Millions of people, especially older adults, lose billions every year to phone scams.
Scammers call and pretend to be:
- "Your bank - give me your OTP"
- "Your grandson - I am in jail, send money"
- "Delivery - your package is stuck, pay a fee"
- "Lottery - you won, pay tax first"

Most people cannot tell if a call is real or fake until it is too late.

## Solution
CallShield AI answers the call BEFORE it reaches you:
1. Twilio picks up the call first
2. AI asks the caller: Who are you? Why are you calling?
3. AI checks for scam signals in real-time
4. If SAFE, AI connects the call to you
5. If FAKE, AI blocks it and sends you a WhatsApp alert

## How It Detects Fake Calls
- OTP / PIN / Password Request = 100% SCAM. Real banks never ask.
- Pressure Tactics: "Send money NOW or your account will close" = Scam signal
- Caller ID Mismatch: Number says USA, but voice / background sounds like a call center
- Known Scam Scripts: Fake bank, fake grandson, fake lottery, fake delivery
- Story Mismatch: Caller says "I am your son John" but your son is David

## Features
- Voice AI: Answers calls, questions caller like a human
- Real-Time Scam Score: 0-100, if score is high, block
- WhatsApp Alert: Sends owner an immediate alert after a blocked call
- Multilingual: English, French, German, Chinese, Pidgin, Igbo, Yoruba, Hausa
- Safe Call Transfer: If call is safe, transfer to owner

## Example
Scammer: "Hello, I am from your bank, give me your OTP to unlock your account"
CallShield: "Banks never ask for OTP. This call is flagged as SCAM."
-> Blocked + WhatsApp sent to owner: "We blocked a fake bank call. It asked for OTP."

## Tech Stack
Python (Flask), Twilio Voice + Twilio Conversation Relay, OpenAI, WhatsApp Cloud API

## How To Test Demo
1. Call the Twilio number
2. Pretend to be a scammer: "Give me your OTP"
3. AI will flag it, block it, send WhatsApp alert
4. Call again as a real person: "I am Dr. Smith, I want to confirm an appointment"
5. AI will allow it

Built for: Twilio Voice AI Hackathon
