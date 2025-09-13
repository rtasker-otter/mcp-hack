import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
import logging

logger = logging.getLogger(__name__)

class SlackClient:
    """
    A client for sending messages to Slack.
    """
    def __init__(self, token, channel_id):
        """
        Initializes the SlackClient.

        Args:
            token (str): Your Slack bot token.
            channel_id (str): The ID of the channel to post to.
        """
        self.client = WebClient(token=token)
        self.channel_id = channel_id

    def send_message(self, text, blocks=None):
        """
        Sends a message to the configured Slack channel.

        Args:
            text (str): The plain-text summary of the message.
            blocks (list, optional): A list of Slack blocks for rich formatting. Defaults to None.

        Returns:
            dict: The API response from Slack, or None if an error occurred.
        """
        try:
            response = self.client.chat_postMessage(
                channel=self.channel_id,
                text=text,
                blocks=blocks
            )
            logger.info(f"Message sent to Slack channel {self.channel_id}")
            return response
        except SlackApiError as e:
            logger.error(f"Error sending message to Slack: {e.response['error']}", exc_info=True)
            return None
