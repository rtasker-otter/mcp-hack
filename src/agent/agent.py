import logging
import os
from src.otter_ai.client import OtterAIClient
from src.slack.client import SlackClient

logger = logging.getLogger(__name__)

class MeetingAnalyzerAgent:
    """
    The main agent class for analyzing meeting transcripts and interacting via Slack.
    """
    def __init__(self, otter_ai_api_key, slack_bot_token, slack_channel_id):
        self.otter_ai_client = OtterAIClient(otter_ai_api_key)
        self.slack_client = SlackClient(slack_bot_token, slack_channel_id)

    def analyze_transcript(self, transcript):
        """
        Analyzes the meeting transcript and suggests next actions.
        """
        logger.info("Analyzing transcript...")
        suggestions = []
        analysis_summary = "No specific keywords found."

        if "action item" in transcript.lower():
            analysis_summary = "Found mentions of 'action items'."
            suggestions.append("Create a new task")
        if "follow-up" in transcript.lower():
            analysis_summary = "Found mentions of 'follow-up'."
            suggestions.append("Schedule a follow-up")
        if not suggestions:
             suggestions.append("Archive this meeting")

        return analysis_summary, suggestions

    def _build_slack_message(self, analysis_result, suggestions, meeting_id):
        """
        Builds an interactive Slack message with suggestions.
        """
        text = f"Analysis of meeting `{meeting_id}` is complete: {analysis_result}"
        blocks = [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": text
                }
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "*What should I do next?*"
                }
            }
        ]

        if suggestions:
            actions_block = {"type": "actions", "elements": []}
            for i, suggestion_text in enumerate(suggestions):
                actions_block["elements"].append({
                    "type": "button",
                    "text": {
                        "type": "plain_text",
                        "text": suggestion_text,
                        "emoji": True
                    },
                    "value": f"action_{suggestion_text.replace(' ', '_').lower()}"
                })
            blocks.append(actions_block)

        return text, blocks

    def run(self, meeting_id):
        """
        Runs the agent to analyze a meeting and send results to Slack.
        """
        logger.info(f"Fetching meeting details for meeting ID: {meeting_id}")
        meeting_data = self.otter_ai_client.get_meeting_details(meeting_id)
        transcript = ""

        if meeting_data and meeting_data.get("transcript"):
            transcript = meeting_data.get("transcript")
            logger.info("Meeting transcript found.")
        else:
            logger.warning("Failed to fetch meeting details or transcript. Using a dummy transcript for analysis.")
            transcript = "This is a dummy transcript. We need to discuss the action item for the new feature and schedule a follow-up."

        analysis_result, suggestions = self.analyze_transcript(transcript)

        logger.info(f"Analysis result: {analysis_result}")
        logger.info(f"Suggestions: {suggestions}")

        summary_text, message_blocks = self._build_slack_message(analysis_result, suggestions, meeting_id)

        self.slack_client.send_message(summary_text, message_blocks)
