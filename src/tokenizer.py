import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

tok = AutoTokenizer.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct")

texto = "The capital of France is"
ids = tok.encode(texto)

print("IDs:", ids)
print("Tokens:", tok.convert_ids_to_tokens(ids))

for i in ids:
    print(i, repr(tok.decode([i])))

print("Texto de volta:", tok.decode(ids))
print("EOS:", tok.eos_token, tok.eos_token_id)
print("Tamanho do vocabulário:", len(tok))

msgs = [{"role": "user", "content": "Oi, tudo bem?"}]
prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
print(prompt)

model = AutoModelForCausalLM.from_pretrained("HuggingFaceTB/SmolLM2-135M-Instruct")
model.eval()

inputs = tok("The capital of France is", return_tensors="pt")
with torch.no_grad():
    logits = model(**inputs).logits[0, -1]   # scores de todo o vocabulário

probs = torch.softmax(logits, dim=-1)
top = torch.topk(probs, 5)
for p, i in zip(top.values, top.indices):
    print(f"{tok.decode([i])!r}: {p.item():.3f}")

