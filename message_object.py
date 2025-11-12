from dataclasses import dataclass

@dataclass
class Message:
    role: str
    content: str
    timestamp: str

class Conversation:
    id: str
    messages: list[Message]

class ChatPayload:
    system_prompt: str
    conversation: list[Conversation]


class LLMMessage:
    role: str
    content: str
    
class LLMRequest:
    messages: list[LLMMessage]
    model: str
    stream: bool
    
    