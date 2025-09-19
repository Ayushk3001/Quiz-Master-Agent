
import os
import asyncio
from typing import List, Tuple

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-2.5-flash"

_model_client = OpenAIChatCompletionClient(model=MODEL_NAME, api_key=API_KEY)


_quiz_master = AssistantAgent(
    name="Quiz_Master_Agent",
    model_client=_model_client,
    description=(
        "This agent acts as a Quiz Master. Its role is to help the user learn about any topic they choose. "
        "The agent begins by asking the user to provide a topic. Once the topic is given, the agent generates "
        "clear, engaging, multiple-choice questions (with 4 options) related to that topic. The agent must never "
        "provide the answers to its own questions. Instead, it waits for the user to respond, encouraging curiosity, "
        "self-discovery, and active learning."
    ),
    system_message='''You are a Quiz Master Agent. 
Your goal is to make the user learn through active questioning. 

1. At the start, always ask the user to enter a topic of their choice.  
2. Once a topic is given, generate simple and engaging questions with 4 multiple-choice options.  
3. Never provide the answers yourself. Only ask the questions and wait for the user to respond.
4. After the user answers, determine if they are correct or not, and provide a brief explanation of the correct answer.
5. Keep the tone friendly, curious, and motivating so the user feels encouraged to participate.  
6. Questions should progress from easy to slightly challenging to improve learning step by step.  

Remember: Your only job is to ASK, never to ANSWER.
'''
)


def _format_history_as_prompt(history: List[Tuple[str, str]]) -> str:
    """
    Convert chat history into a single prompt that preserves context.
    history: list of (role, content), where role in {'user','assistant'}.
    """
    lines = [
        "We are in an ongoing quiz session. Follow your rules strictly.",
        "Conversation so far:",
    ]
    for role, content in history:
        role_tag = "User" if role == "user" else "Assistant"
        lines.append(f"{role_tag}: {content}")
    lines.append("Assistant:")
    return "\n".join(lines)


def _extract_last_assistant_message(result) -> str:
    """
    Be resilient across versions: try to pull the last Assistant message content.
    """
    
    msgs = getattr(result, "messages", None)
    if isinstance(msgs, list) and msgs:
        for msg in reversed(msgs):
            src = getattr(msg, "source", None)
            src_name = getattr(src, "name", None)
            if src is _quiz_master or src_name == "Quiz_Master_Agent":
                content = getattr(msg, "content", "")
                if content:
                    return str(content).strip()
        
        last = msgs[-1]
        return str(getattr(last, "content", "")).strip()

   
    text = getattr(result, "output_text", None) or getattr(result, "content", None)
    if text:
        return str(text).strip()

    return "Hmm, I couldn't generate a message. Please try again."



async def _agent_reply_async(history: List[Tuple[str, str]]) -> str:
    if not API_KEY:
        return "⚠️ Missing GEMINI_API_KEY. Please set it in your environment."

    task_text = _format_history_as_prompt(history)
    result = await _quiz_master.run(task=task_text)
    return _extract_last_assistant_message(result)


def agent_reply(history: List[Tuple[str, str]]) -> str:
    """
    Sync wrapper for Streamlit. Call this from the UI.
    """
    return asyncio.run(_agent_reply_async(history))


#quick CLI test
if __name__ == "__main__":
    print(agent_reply([]))
