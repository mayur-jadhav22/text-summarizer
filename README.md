# AI Text Summarizer

A beginner-friendly Python/Streamlit demonstration of **extractive** and **abstractive** text summarization.

> **Portfolio note:** This implementation was generated as a learning starter project in November 2026 and should be reviewed, tested, and customized before describing it as independently developed.

## Features
- Paste text into a web interface
- Extractive summaries using word-frequency sentence ranking (offline)
- Optional transformer-based abstractive summaries (requires downloading a pretrained model)
- Adjustable extractive summary length
- Basic unit tests for extractive mode

## Tech stack
Python, Streamlit, Hugging Face Transformers, PyTorch.

## Run locally
```bash
git clone https://github.com/sunraku20/text-summarizer.git
cd text-summarizer
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

**First run:** Abstractive mode downloads `sshleifer/distilbart-cnn-12-6` and may need significant memory, disk space and internet access. Extractive mode runs without model downloads.

## Run tests
```bash
python -m unittest discover -s tests
```

## Limitations
The extractive algorithm uses simple English-language word frequency and sentence punctuation rules. Transformer input is truncated for long articles. This is a demonstration, not a production-grade summarizer; results should be checked for factual accuracy.

## Future improvements
Chunking for long documents, additional evaluation metrics (ROUGE), model caching, multilingual support, and deployment.
