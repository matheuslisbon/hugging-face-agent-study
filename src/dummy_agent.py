import json
from huggingface_hub import InferenceClient
from prompts.dummy import SYSTEM_PROMPT
from tools.get_weather import get_weather

client = InferenceClient(base_url="http://localhost:11434/v1", api_key="ollama")

messages = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": "What's the weather in Paris ?"},
]

# 1ª chamada: o modelo deve parar antes da Observation
out = client.chat.completions.create(
    model="qwen3:4b",
    messages=messages,
    stop=["Observation:"],
    max_tokens=512,
)
texto = out.choices[0].message.content
print("MODELO:\n", texto)

# lê a ação que o modelo escolheu, sem fixar a cidade no código
acao = json.loads(texto[texto.find("{"): texto.rfind("}") + 1])
resultado = get_weather(acao["action_input"]["location"])

# a Observation real entra como mensagem do usuário
messages.append({"role": "assistant", "content": texto})
messages.append({"role": "user", "content": f"Observation: {resultado}"})

# 2ª chamada: o modelo responde com base no dado real
out = client.chat.completions.create(
    model="qwen3:4b",
    messages=messages,
    stop=["Observation:"],
    max_tokens=512,
)
print("FINAL:\n", out.choices[0].message.content)