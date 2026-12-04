
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# 1. Load a small open-source language model
model_name = "gpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

model.eval()

# 2. Give input text (prompt)
prompt = "Artificial intelligence is"

inputs = tokenizer(prompt, return_tensors="pt")

# 3. Get model predictions
with torch.no_grad():
    outputs = model(**inputs)

# 4. Extract logits for the next token
logits = outputs.logits[0, -1, :]

# 5. Convert logits into probabilities using Softmax
probabilities = torch.softmax(logits, dim=-1)

# 6. Find Top-K most probable next tokens
top_k = 10
top_probs, top_indices = torch.topk(probabilities, top_k)

# 7. Display results
print("\nInput Prompt:", prompt)
print("\nTop 10 Next Token Predictions:\n")

for i in range(top_k):
    token_id = top_indices[i].item()
    token = tokenizer.decode([token_id])
    probability = top_probs[i].item()

    print(f"{i+1}. Token: {repr(token):15} | Probability: {probability:.6f} | {probability*100:.4f}%")

# 8. Display raw logits of the top candidates
print("\nRaw Logits of Top 10 Candidates:\n")

for i in range(top_k):
    token_id = top_indices[i].item()
    token = tokenizer.decode([token_id])
    raw_logit = logits[token_id].item()

    print(f"Token: {repr(token):15} | Logit: {raw_logit:.4f}")
