import anthropic
import os

from anthropic import Anthropic

# 環境変数からAPIキーを取得
client = Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY")
)

#client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What should I search for to find the latest developmens in renewable energy?"
        }
    ]
)
print(message.content)