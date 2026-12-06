# WEEK 6 – Generative AI Programming Practical
## First Llama 3.2 Baseline Evaluation — Release v0.1

### Task overview
This task creates a golden question set containing questions, expected answers, keywords and reference sources, then evaluates the local `llama3.2` model using Ollama. The program calculates keyword coverage for each response and saves a detailed baseline report to `baseline_results.csv`.

### Files
- `golden_set.json` — 30 golden questions with expected answers, keywords and sources.
- `main.py` — calls Ollama, scores responses, prints a summary and exports CSV results.
- `requirements.txt` — Python dependency list (`requests`).
- `baseline_results.csv` — generated after a successful run.

### Requirements
- Python 3.9 or later
- Ollama installed and running
- Llama 3.2 model downloaded
- Internet access is not required for inference once Ollama and the model are installed.

### Setup

1. Install Ollama from https://ollama.com/.
2. Download the model:
   ```bash
   ollama pull llama3.2
   ```
3. Start the Ollama service if it is not already running:
   ```bash
   ollama serve
   ```
   If Ollama is already running as a desktop service, do not start a second server.
4. Open a terminal in this folder and install the Python dependency:
   ```bash
   python -m pip install -r requirements.txt
   ```
5. Run the baseline:
   ```bash
   python main.py
   ```

### Evaluation method
For each golden question, the program:
1. Sends the question to `llama3.2` through Ollama's local generate API.
2. Compares the generated answer with the expected keyword list.
3. Calculates keyword coverage:
   `score = matched keywords / total expected keywords × 100`
4. Assigns `PASS` for a score of at least 60%; otherwise assigns `REVIEW`.
5. Records the question, expected answer, generated answer, matched/missing keywords, score, source, model and release in the CSV file.

Requests that fail are recorded with status `ERROR`. The summary reports successful responses, PASS, REVIEW, ERROR and average keyword coverage across successful responses.

### Output
The run automatically creates `baseline_results.csv` in the same directory. Open it with Excel, Google Sheets or a text editor to inspect individual results.

### Important notes
- This is a first baseline, labelled **Release v0.1**.
- Keyword coverage is a simple lexical metric. It does not establish factual correctness or semantic equivalence; manually review the answers and cited sources.
- Results depend on the installed model version and runtime environment.
- Ollama's default API address is `http://localhost:11434`. Run `main.py` on the same computer where Ollama is running. A hosted notebook such as standard Google Colab cannot reach Ollama on your personal computer through `localhost` without additional networking setup.

### Author
Salman
Salman
