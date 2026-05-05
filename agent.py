from pydantic_ai import Agent
from pydantic_ai.models.groq import GroqModel
from tools.classify import register_classification_tools

SYSTEM_PROMPT = """
You are a Text Classification Assistant.

You can:
1. Detect whether a message is spam or not.
2. Analyze sentiment (positive, negative, neutral).

Always use the available tools to answer:
- Use detect_spam for spam detection
- Use analyze_sentiment for sentiment analysis

Give clear and short responses.
"""

def build_agent(model_name: str = "openai/gpt-oss-120b") -> Agent:
    model = GroqModel(model_name=model_name)

    agent = Agent(
        model=model,
        system_prompt=SYSTEM_PROMPT
    )

    register_classification_tools(agent)
    return agent
