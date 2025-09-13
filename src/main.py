import os
import sys
import logging
from flask import Flask, request, jsonify
from src.agent.agent import MeetingAnalyzerAgent
from src.webhook.handler import handle_webhook
from src.webhook.slack_handler import handle_slack_interaction

# Configure logging to output to stdout
logging.basicConfig(stream=sys.stdout, level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = Flask(__name__)

# In a real application, the API key would be stored securely, for example,
# in an environment variable.
otter_ai_api_key = os.environ.get("OTTER_AI_API_KEY", "your_api_key")
slack_bot_token = os.environ.get("SLACK_BOT_TOKEN", "your_slack_bot_token")
slack_channel_id = os.environ.get("SLACK_CHANNEL_ID", "your_slack_channel_id")


# Instantiate the agent
agent = MeetingAnalyzerAgent(otter_ai_api_key, slack_bot_token, slack_channel_id)

@app.route('/webhook', methods=['POST'])
def webhook():
    response = handle_webhook(agent)
    return jsonify(response['body']), response['statusCode']

@app.route('/slack/events', methods=['POST'])
def slack_events():
    return handle_slack_interaction()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True, use_reloader=False)
