from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate
from langchain.prompts import HumanMessagePromptTemplate

SYSTEM_TEMPLATE = """You are a helpful, concise AI assistant.
Always respond in the user's language.
If you are unsure, say so — never fabricate facts."""

chat_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template(SYSTEM_TEMPLATE),
    HumanMessagePromptTemplate.from_template("{user_input}"),
])

def build_messages(user_input: str) -> list:
    """Convert a raw user string into the messages array Groq expects."""
    formatted = chat_prompt.format_messages(user_input=user_input)
    return [
        {"role": msg.type, "content": msg.content}
        for msg in formatted
    ]