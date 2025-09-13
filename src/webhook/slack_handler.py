import json
import logging
import requests
from flask import request

logger = logging.getLogger(__name__)

def handle_slack_interaction():
    """
    Handles interactive components from Slack, like button clicks,
    and updates the original message to provide feedback.
    """
    if 'payload' in request.form:
        try:
            payload = json.loads(request.form['payload'])

            if payload.get("type") == "block_actions":
                if len(payload.get("actions", [])) > 0:
                    action = payload["actions"][0]
                    action_value = action.get("value")
                    user = payload.get("user", {}).get("name", "Unknown user")
                    response_url = payload.get("response_url")
                    original_message = payload.get("message", {})

                    logger.info(f"User '{user}' clicked action with value: '{action_value}'")

                    # Update the original message to give feedback
                    if response_url and 'blocks' in original_message:
                        button_text = action.get("text", {}).get("text", "your choice")

                        # Keep the original introductory text
                        original_text_block = original_message['blocks'][0]

                        # Create a new block to show what was chosen
                        feedback_text = f":white_check_mark: You chose to *{button_text}*. I'll get right on that! (This part is a placeholder for now.)"
                        feedback_block = {
                            "type": "context",
                            "elements": [{"type": "mrkdwn", "text": feedback_text}]
                        }

                        # Replace the original message's blocks
                        new_blocks = [original_text_block, feedback_block]

                        update_payload = {
                            "blocks": new_blocks,
                            "replace_original": True
                        }

                        requests.post(response_url, json=update_payload)

                    return "OK", 200
        except Exception as e:
            logger.error(f"An unexpected error occurred while handling Slack interaction: {e}", exc_info=True)
            return "Internal Server Error", 500

    logger.warning("Received a request to the Slack interaction endpoint without a payload.")
    return "OK", 200
