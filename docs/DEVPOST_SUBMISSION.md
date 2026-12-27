# Devpost Submission Copy — AEGIS-RELAY v2.0.0

## Project Title
AEGIS-RELAY — Real-Time Bidirectional Twilio ConversationRelay Voice AI Hotline

## Elevator Pitch (<= 200 chars)
Sub-second Twilio ConversationRelay voice hotline for municipal & utility emergencies with true barge-in memory repair, multi-turn slot filling, live SQLite dispatch, SMS receipts, and bilingual EN/TR.

## What It Does
AEGIS-RELAY turns any Twilio phone number or WebRTC browser softphone into a rapid-response municipal & utility emergency dispatch hotline:
- **Bidirectional Low-Latency Streaming**: Uses Twilio Programmable Voice `<Connect><ConversationRelay/></Connect>` with semantic `turnDetection`, `echoPromptFiltering`, and prosody-aware clause token streaming.
- **True Barge-In Unheard-Content Repair**: Uses ConversationRelay's `utteranceUntilInterrupt` payload to split planned responses into *heard* vs. *unheard* text—recovering naturally when callers interrupt before hearing their ticket code.
- **Multi-Turn Slot Filling & Live Omnichannel Tools**: Asks for missing street addresses, dispatches crews in SQLite, sends Twilio Programmable SMS receipts, handles 4-digit DTMF lookups, switches live between `en-US` and `tr-TR`, and executes warm supervisor handoffs.
- **Adversarial Voice Safety**: Blocks spoken prompt-injection attacks and masks caller phone PII across public dashboards.

## Built With
`twilio`, `conversation-relay`, `twiml`, `programmable-voice`, `programmable-sms`, `webrtc`, `python`, `websockets`, `sqlite`, `html5`, `github-pages`
