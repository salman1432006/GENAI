import csv
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# ------------------------------------------------
# 1. Load a small open-source language model
# ------------------------------------------------

MODEL_NAME = "openai-community/gpt2"
TOP_K = 5
OUTPUT_FILE = "week7_probability_results.csv"

print("Loading GPT-2 model...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
model.eval()

# Use GPU when available; otherwise use CPU.
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device)

print(f"Model loaded successfully on {device}!")

# ------------------------------------------------
# 2. Define prompts
# ------------------------------------------------

prompts = [
    "The cat is",
    "Artificial intelligence is",
    "India is a",
    "Machine learning helps"
]

results = []

# ------------------------------------------------
# 3. Inspect logits and probabilities
# ------------------------------------------------

for prompt in prompts:
    print("\n" + "=" * 60)
    print("PROMPT:", prompt)
    print("=" * 60)

    # Tokenize the input prompt and move tensors to the model device.
    inputs = tokenizer(prompt, return_tensors="pt").to(device)

    print("Input Token IDs:", inputs["input_ids"][0].tolist())

    # Get model predictions without calculating gradients.
    with torch.no_grad():
        outputs = model(**inputs)

    # Logits at the final input position predict the next token.
    logits = outputs.logits[0, -1, :]

    # Convert logits into a probability distribution.
    probabilities = torch.softmax(logits, dim=-1)

    # Select the TOP_K most probable next tokens.
    top_probs, top_ids = torch.topk(probabilities, TOP_K)

    print(f"\nTop {TOP_K} Next-Token Candidates:")
    print("-" * 50)

    for rank, (token_id, probability) in enumerate(
        zip(top_ids, top_probs), start=1
    ):
        token_id_value = token_id.item()
        token = tokenizer.decode([token_id_value])
        prob = probability.item()

        print(
            f"Rank: {rank} | "
            f"Token: {repr(token)} | "
            f"Token ID: {token_id_value} | "
            f"Probability: {prob:.6f}"
        )

        results.append([
            prompt,
            rank,
            token,
            token_id_value,
            round(prob, 8)
        ])

# ------------------------------------------------
# 4. Save results to CSV
# ------------------------------------------------

with open(
    OUTPUT_FILE,
    "w",
    newline="",
    encoding="utf-8"
) as file:
    writer = csv.writer(file)

    writer.writerow([
        "Prompt",
        "Rank",
        "Candidate Token",
        "Token ID",
        "Probability"
    ])

    writer.writerows(results)

print(f"\nResults saved to {OUTPUT_FILE}")
print(f"Total rows written: {len(results)}")
