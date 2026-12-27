# AEGIS-RELAY v2.0.0 (`twilio-aegis-relay`)

[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)
[![Twilio: ConversationRelay + Voice + SMS](https://img.shields.io/badge/Twilio-ConversationRelay_%2B_Voice_%2B_SMS-f22f46.svg)](src/aegis_relay_server.py)
[![Benchmark: 200/200 Calls Passed](https://img.shields.io/badge/200--Call_Benchmark-200%2F200_Passed-06b6d4.svg)](artifacts/simulation_benchmark_report.json)
[![YouTube Demo (1m 36s)](https://img.shields.io/badge/YouTube_Demo-1m_36s_Voice_%2B_DTMF-ff0000.svg?logo=youtube)](https://youtu.be/ydvK9v5iQl8)
[![Live Voice Console](https://img.shields.io/badge/Live_Console-GitHub_Pages_%2B_Web_Speech-f59e0b.svg)](https://niqhter.github.io/twilio-aegis-relay/)

**Real-Time Bidirectional Twilio ConversationRelay Voice AI Hotline for Municipal & Utility Rapid Dispatch**  
*Built for the Devpost Twilio Voice AI Hackathon — Track 1: The Voice AI Agent (MIT License)*

![AEGIS-RELAY Cover](assets/gallery/00_Devpost_Cover_Thumbnail_3x2.png)


## Live Demo Video (1m 36s — Spoken English Dialogue & ITU-T DTMF Audio)

- **Watch on YouTube**: [https://youtu.be/ydvK9v5iQl8](https://youtu.be/ydvK9v5iQl8) (https://www.youtube.com/watch?v=ydvK9v5iQl8)
- **Highlights**: `[00:00:01]` Incoming Emergency & Missing-Address Slot Fill • `[00:00:20]` Mid-Sentence Barge-In & Unheard-Ticket Recovery • `[00:00:33]` 4-Digit DTMF Lookup & Live `tr-TR` Language Switch • `[00:00:48]` Omnichannel SMS + WebRTC JWT + HMAC • `[00:01:05]` Spoken Prompt-Injection Guard & Warm Supervisor Handoff • `[00:01:20]` 200/200 Automated Suite Summary

## 1. Engineering Highlights
1. **Native Twilio ConversationRelay Protocol (`<Connect><ConversationRelay .../></Connect>`)**: Semantic `turnDetection="true"`, `echoPromptFiltering="true"`, `partialPrompts="true"` (`turn-state`), `applicationReconnect="true"`, preemptible `play` earcons, `sendDigits` IVR extensions, and `X-Twilio-Signature` HMAC-SHA1 verification on both HTTP and WebSocket upgrades.
2. **True Barge-In Unheard-Content Memory Repair**: Tracks exact `utteranceUntilInterrupt` prefixes against planned spoken utterances so when a caller barges in *before* hearing their dispatch code and asks *"What ticket number did you assign?"*, AEGIS-RELAY recovers the unheard code seamlessly.
3. **Multi-Turn Slot Filling & Omnichannel Twilio Stack**: Prompts naturally for missing street addresses, executes live SQLite dispatch & inspection tools, triggers **Twilio Programmable SMS** confirmation receipts, mints **Twilio Voice JS SDK (WebRTC)** RFC-7519 HS256 JWT tokens (`/api/voice/token`), and switches mid-call between `en-US` and `tr-TR`.
4. **Voice Prompt-Injection Guard & PII Masking**: Deterministic spoken jailbreak protection (`100%` blocked across adversarial trials) and zero raw phone PII leakage on public dashboards.

![200-Call Benchmark](assets/gallery/01_200Call_Latency_BargeIn_Benchmark_3x2.png)

## 2. Deterministic 200-Call Verification Benchmark (`seed=2027`)

| Metric | Result |
| :--- | :---: |
| **Canonical Deep ConversationRelay Scenarios** | `8/8 PASS` |
| **200-Episode Multi-Scenario Stress Suite** | `200/200 PASS` |
| **P50 / P95 Turn Framing & Tool Execution** | `23.141 ms` / `48.942 ms` |
| **Max Mid-Sentence Barge-In Stream Cancel** | `0.026 ms` |
| **Public Dashboard Caller Phone PII Leakage** | `0 B leaked` |

## 3. Quickstart
```bash
# 1. Run full unit + 8-scenario E2E + 200-call benchmark & regenerate repo artifacts
python3 src/aegis_relay_server.py --mode verify

# 2. Run environment & Twilio readiness doctor
python3 src/aegis_relay_server.py --doctor

# 3. Launch live HTTP TwiML + ConversationRelay WebSocket + Ops Dashboard
python3 src/aegis_relay_server.py --mode serve --host 0.0.0.0 --port 8080

# 4. Trigger instant live PSTN outbound verification call once .env has Twilio keys
python3 src/aegis_relay_server.py --call +15550199999
```

## System Architecture & Live GitHub Pages Endpoints

![AEGIS-RELAY Architecture](assets/gallery/02_ConversationRelay_Architecture_3x2.png)

- **Interactive Voice Ops Console**: https://niqhter.github.io/twilio-aegis-relay/
- **Well-Known Voice Agent Card**: https://niqhter.github.io/twilio-aegis-relay/.well-known/agent.json
- **OpenAPI 3.1 Specification**: https://niqhter.github.io/twilio-aegis-relay/api/openapi.json
- **ConversationRelay TwiML XML**: https://niqhter.github.io/twilio-aegis-relay/twiml/voice.xml
- **200-Call Telemetry Report JSON**: https://niqhter.github.io/twilio-aegis-relay/api/benchmark.json
