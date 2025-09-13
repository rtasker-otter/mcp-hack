# Otter.ai Meeting Analyzer Agent

This agent is triggered by a webhook from Otter.ai when a meeting recording is ready. It then pulls the meeting details, including the transcript, from Otter.ai using the MCP (Meeting Connector Platform). After retrieving the data, the agent analyzes the conversation to determine the next steps.

## Features

- **Webhook-driven:** The agent is triggered by Otter.ai webhooks, ensuring timely processing of meeting data.
- **MCP Integration:** It uses the MCP to securely fetch meeting details from Otter.ai.
- **Conversation Analysis:** The agent includes logic to analyze the meeting transcript and make decisions.
- **Extensible:** The agent's decision-making process can be easily extended to support various use cases.

## How it works

1. **Webhook Trigger:** Otter.ai sends a webhook to a predefined endpoint when a meeting recording is processed and ready.
2. **Meeting Details Retrieval:** The agent receives the webhook, extracts the necessary information, and uses the Otter.ai API to pull the full meeting details, including the transcript.
3. **Conversation Analysis:** The agent's core logic processes the transcript to identify key topics, action items, or other relevant information.
4. **Decision Making:** Based on the analysis, the agent decides on the next course of action. This could involve sending a summary email, creating a task in a project management tool, or triggering another workflow.
