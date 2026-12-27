# Devpost Complete Submission Copy — AEGIS-RELAY: Twilio ConversationRelay Voice AI Hotline (v3.2.0)

## Project Name (54 / 60 chars)
`AEGIS-RELAY: Twilio ConversationRelay Voice AI Hotline`

## Elevator Pitch (195 / 200 chars)
`Real-time Twilio ConversationRelay voice hotline for municipal & utility emergencies with true barge-in memory repair, multi-turn slot filling, SQLite dispatch, SMS receipts, and bilingual EN/TR.`

## Links
- **Try It Out #1 (Live Voice AI Console)**: `https://niqhter.github.io/twilio-aegis-relay/`
- **Try It Out #2 / Public Code Repo (MIT)**: `https://github.com/NiqHteR/twilio-aegis-relay`
- **Video Demo Link (1m 36s YouTube)**: `https://youtu.be/ydvK9v5iQl8`

## Built With Tags
`twilio`, `conversation-relay`, `programmable-voice`, `twiml`, `programmable-sms`, `webrtc`, `python`, `websockets`, `sqlite`, `javascript`, `html5`, `github-pages`

## About the Project (Copy-Paste Directly into Devpost Markdown Box)

## Inspiration
During municipal water-main bursts, transformer sparks, or severe road hazards, callers dialing emergency utility hotlines often face rigid touch-tone trees or high-latency bots that talk over urgent updates. Under real stress, citizens speak in fragments, omit street numbers on the first turn, and interrupt mid-sentence when conditions change. We built **AEGIS-RELAY** to show how **Twilio ConversationRelay** enables a natural, interruptible, tool-grounded emergency dispatch voice hotline.

## What it does
**AEGIS-RELAY** turns a Twilio Programmable Voice number and browser WebRTC softphone into a low-latency municipal and utility rapid-dispatch hotline powered by **Twilio ConversationRelay**:
* **Bidirectional Low-Latency Token Streaming**: Connects incoming and outbound calls via `<Connect><ConversationRelay/></Connect>` with semantic `turnDetection="true"`, `echoPromptFiltering="true"`, `partialPrompts="true"` (`turn-state`), `applicationReconnect="true"`, and prosody-aware 4-word breath-group streaming.
* **Barge-In Unheard-Content Memory Repair**: Compares ConversationRelay's `utteranceUntilInterrupt` prefix against the planned spoken response ($U_{\text{unheard}} = U_{\text{planned}} \setminus U_{\text{heard}}$). When a caller interrupts before hearing their assigned ticket code and asks *"What ticket number did you assign?"*, AEGIS-RELAY recovers the exact unheard code naturally.
* **Multi-Turn Slot Filling & Omnichannel Twilio Tools**: Detects missing street addresses and asks a focused follow-up question before dispatching a crew in SQLite (`AEG-xxxx`), triggers **Twilio Programmable SMS** confirmation receipts (`/Messages.json`), resolves 4-digit **DTMF** keypad lookups, switches live mid-call between English (`en-US`) and Turkish (`tr-TR`), mints **Twilio Voice JS SDK** HS256 JWT tokens (`/api/voice/token`), and performs warm supervisor handoffs (`sendDigits` + `end` JSON `handoffData`).
* **Spoken Prompt-Injection Guard & PII Masking**: Blocks spoken instruction-override or data-exfiltration attempts via `VoiceSafetyGuard` and masks caller phone numbers (`+1555***4821`) across public dashboards.

## How we built it
* **Twilio Voice & ConversationRelay Core**: Engineered a zero-external-dependency Python 3.12 RFC-6455 Asyncio WebSocket + HTTP server implementing `setup` (initial & reconnect), `prompt` (interim pre-warm & final turn), `interrupt`, `dtmf`, `language`, `play`, `sendDigits`, and `end` frames.
* **Cryptographic Webhook & WebRTC Security**: Implemented `X-Twilio-Signature` HMAC-SHA1 verification across both HTTP TwiML webhooks (`/twiml/voice`) and WebSocket upgrades (`/ws/conversation-relay`), alongside an RFC-7519 HS256 `twilio-fpa;v=1` JWT generator for browser WebRTC calls.
* **Spoken-Word TTS Normalizer & Dual-Mode Ops Console**: Built a spoken normalizer (`AEG-4821` $\rightarrow$ *"A E G four eight two one"*, `$20.50` $\rightarrow$ *"twenty dollars and fifty cents"*) and an HTML5 operations console (`docs/index.html`) supporting live Python WebSocket streaming, Web Speech API browser voice barge-in, and outbound PSTN call triggering.

## Challenges we ran into
* **Mid-Sentence Barge-In Desynchronization**: Standard LLM chat histories store the full generated paragraph even if the caller interrupted after three words. Tracking `utteranceUntilInterrupt` against streamed token chunks solved context drift and enabled accurate unheard-ticket recovery.
* **Partial Prompt Silence Discipline**: Enabling `partialPrompts="true"` helps pre-warm intent classification, but speaking before `last: true` causes voice collisions. Enforcing strict silence on `interim` frames while pre-indexing tool categories kept turn-taking clean.
* **TTS Pronunciation of Codes & Abbreviations**: Raw alphanumeric IDs and street abbreviations (`St.`, `Ave.`, `SMS`, `ETA`) sound robotic unless normalized into spoken tokens prior to chunk streaming.

## Accomplishments that we're proud of
* **200-Scenario Automated ConversationRelay Stress Suite (`seed=2027`)**: Passed `200/200` deterministic local loopback call episodes covering direct dispatch, multi-turn address slot filling, mid-sentence barge-in recovery, 4-digit DTMF lookups, bilingual switching, and adversarial prompt-injection defense (`23.1 ms` median / `48.9 ms` P95 local framing & SQLite tool turnaround; `0.026 ms` local stream-task cancel; `0 B` public PII leakage—while real PSTN and cloud STT/TTS calls naturally add network transit latency).
* **Zero-Friction Open-Source Reproducibility**: Shipped under an OSI-approved **MIT License** with automated GitHub Actions CI and a live interactive GitHub Pages console.

## What we learned
* Designing for voice-first telephony requires treating **interruption as a first-class state transition** rather than an error: concise two-sentence turns, clause-aligned token chunks, and `echoPromptFiltering="true"` dramatically improve conversational flow.
* Combining deterministic SQLite tool execution with optional live LLM phrasing prevents hallucinated dispatch IDs or ETAs during high-urgency calls.

## What's next for AEGIS-RELAY: Twilio ConversationRelay Voice AI Hotline
* **GIS Crew Telemetry & Live Outbound ETA Alerts**: Connect real municipal GIS vehicle coordinates so citizens receive proactive Twilio Voice/SMS callbacks when a hydro or grid crew arrives on-site.
* **Expanded Multilingual Coverage & Twilio Media Streams Forensics**: Add Spanish, German, and Arabic `<Language>` profiles alongside acoustic noise-level triage for severe-weather hotlines.
