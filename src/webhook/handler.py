import json
import logging
from flask import request

logger = logging.getLogger(__name__)

def handle_webhook(agent):
    """
    Handles incoming webhooks from Otter.ai.
    """
    if request.method != 'POST':
        return {
            'statusCode': 405,
            'body': json.dumps({'message': 'Method Not Allowed'})
        }

    try:
        data = request.get_json()
        logger.info(f"Received webhook data: {data}")
        meeting_id = data.get("meeting_id")
        if meeting_id:
            # In a real application, you might want to run this in a background thread
            agent.run(meeting_id)
            return {
                'statusCode': 200,
                'body': json.dumps({'message': 'Webhook received and agent triggered.'})
            }
        else:
            logger.warning("Missing meeting_id in webhook payload.")
            return {
                'statusCode': 400,
                'body': json.dumps({'message': 'Missing meeting_id in webhook payload.'})
            }
    except Exception as e:
        logger.error(f"Error processing webhook: {e}", exc_info=True)
        return {
            'statusCode': 500,
            'body': json.dumps({'message': 'Internal Server Error'})
        }
