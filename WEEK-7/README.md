# Week 7 – Generative AI Programming Practical

## Objective
Inspect next-token logits, probabilities, and top-k candidate tokens using GPT-2 and Hugging Face Transformers.

## Files
- `main.py` – loads GPT-2, evaluates the four prompts, prints the top-5 next-token candidates, and saves the results.
- `requirements.txt` – Python dependencies.

## Run in VS Code / terminal

1. Open this folder in VS Code.
2. Create and activate a virtual environment (recommended).
3. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Run:

   ```bash
   python main.py
   ```

The first run downloads the GPT-2 model from Hugging Face and requires an internet connection. Later runs can use the cached model.

## Output
The program creates `week7_probability_results.csv` in the same folder. It contains one row for each prompt's top-5 next-token candidates (20 rows total), with the prompt, rank, candidate token, token ID, and probability.

The program automatically uses a CUDA GPU when available; otherwise it runs on CPU.

##AUTHOR

SALMAN
