from huggingface_hub import InferenceClient
from prompts.dummy import SYSTEM_PROMPT
from tools.get_weather import get_weather

client = InferenceClient(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

output = client.chat.completions.create(
    model="qwen3:4b",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "What is the weather in New York?"},
        {"role": "assistant", "content": get_weather("New York")}
    ],
    stream=False,
    extra_body=False
)

print(output.choices[0].message.content)