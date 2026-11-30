"""
Week 4 - Tokenizer Lab
Comparison of BPE (GPT-2), WordPiece (multilingual BERT) and
SentencePiece (XLM-R) tokenizers on English, Telugu and Hindi text.

Run:  python tokenizer_comparison.py
Also saves the full result to output.txt (UTF-8).
"""
import sys

from transformers import AutoTokenizer

# Telugu / Hindi characters can fail to print on some Windows consoles.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

TOKENIZERS = {
    "BPE - GPT-2": "gpt2",
    "WordPiece - Multilingual BERT": "bert-base-multilingual-cased",
    "SentencePiece - XLM-R": "xlm-roberta-base",
}

TEXTS = {
    "English": "Artificial intelligence is changing the world.",
    "Telugu": "కృత్రిమ మేధస్సు ప్రపంచాన్ని మారుస్తోంది.",
    "Hindi": "कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।",
}

OUTPUT_FILE = "output.txt"


def load_tokenizers():
    loaded = {}
    for display_name, model_name in TOKENIZERS.items():
        print(f"Loading {display_name}...")
        loaded[display_name] = AutoTokenizer.from_pretrained(model_name)
    return loaded


def compare_tokenizers(loaded_tokenizers):
    lines = []
    for language, text in TEXTS.items():
        lines.append("\n" + "=" * 75)
        lines.append(f"LANGUAGE: {language}")
        lines.append(f"INPUT TEXT: {text}")
        lines.append("=" * 75)

        for tokenizer_name, tokenizer in loaded_tokenizers.items():
            encoded = tokenizer(text, add_special_tokens=True, truncation=False)
            token_ids = encoded["input_ids"]
            tokens = tokenizer.convert_ids_to_tokens(token_ids)

            lines.append(f"\n{tokenizer_name}")
            lines.append(f"Tokens     : {tokens}")
            lines.append(f"Token IDs  : {token_ids}")
            lines.append(f"Token count: {len(token_ids)}")
    return "\n".join(lines)


def main():
    tokenizers = load_tokenizers()
    report = compare_tokenizers(tokenizers)
    print(report)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    print(f"\nSaved results to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
