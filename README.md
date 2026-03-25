# Otter.ai Meeting Analyzer Agent

A webhook-driven agent that automatically analyzes Otter.ai meeting transcripts and posts actionable insights to Slack.

## How it works

1. **Webhook trigger** — Otter.ai sends a webhook to `/webhook` when a meeting recording is ready.
2. **Transcript retrieval** — The agent fetches the full meeting details and transcript via the Otter.ai API.
3. **Analysis** — The transcript is scanned for key signals (action items, follow-ups, etc.).
4. **Slack notification** — An interactive Slack message is posted with a summary and suggested next steps as clickable buttons.
5. **Slack interactions** — User button clicks are received at `/slack/events` for downstream handling.

## Project structure

```
src/
├── main.py               # Flask app, webhook + Slack event endpoints
├── agent/
│   └── agent.py          # MeetingAnalyzerAgent — core analysis and Slack message logic
├── otter_ai/
│   └── client.py         # Otter.ai API client
├── slack/
│   └── client.py         # Slack SDK wrapper
└── webhook/
    ├── handler.py         # Otter.ai webhook handler
    └── slack_handler.py   # Slack interactive component handler
```

## Setup

### Prerequisites

- Python 3.8+
- An [Otter.ai](https://otter.ai) account with API access
- A Slack app with `chat:write` permissions and an incoming webhook configured

### Installation

```bash
pip install -r requirements.txt
```

### Environment variables

| Variable | Description |
|---|---|
| `OTTER_AI_API_KEY` | Your Otter.ai API key |
| `SLACK_BOT_TOKEN` | Slack bot OAuth token (`xoxb-...`) |
| `SLACK_CHANNEL_ID` | ID of the Slack channel to post summaries to |

### Running locally

```bash
export OTTER_AI_API_KEY=your_key
export SLACK_BOT_TOKEN=xoxb-your-token
export SLACK_CHANNEL_ID=C0123456789

python -m src.main
```

The server starts on port `5001`.

### Webhook configuration

Point your Otter.ai webhook to:
```
https://<your-host>/webhook
```

Point your Slack app's Interactivity & Shortcuts request URL to:
```
https://<your-host>/slack/events
```

## Dependencies

- [Flask](https://flask.palletsprojects.com/) — web server
- [slack_sdk](https://slack.dev/python-slack-sdk/) — Slack API client
- [requests](https://docs.python-requests.org/) — HTTP client for Otter.ai API
