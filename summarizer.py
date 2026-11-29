"""Two educational summarization methods: frequency-based extractive and transformer-based abstractive."""
import re
from collections import Counter

STOPWORDS = set("a an and are as at be by for from has have in is it its of on or that the their this to was were will with you your we our they them he she not".split())


def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"(?<=[.!?])\\s+", text.strip()) if part.strip()]


def summarize_extractive(text: str, num_sentences: int = 3) -> str:
    sentences = split_sentences(text)
    if not sentences:
        return ""
    if len(sentences) <= num_sentences:
        return " ".join(sentences)
    words = re.findall(r"[a-zA-Z]+", text.lower())
    counts = Counter(word for word in words if word not in STOPWORDS and len(word) > 2)
    if not counts:
        return " ".join(sentences[:num_sentences])
    scores = []
    for index, sentence in enumerate(sentences):
        tokens = re.findall(r"[a-zA-Z]+", sentence.lower())
        scores.append((sum(counts[token] for token in tokens) / max(len(tokens), 1), index))
    chosen = sorted(idx for _, idx in sorted(scores, reverse=True)[:num_sentences])
    return " ".join(sentences[idx] for idx in chosen)


def summarize_abstractive(text: str) -> str:
    if not text.strip():
        return ""
    from transformers import pipeline
    # Public pretrained model; downloads on first run (internet access required).
    summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    words = len(text.split())
    if words < 35:
        return text.strip()
    result = summarizer(text, max_length=min(130, max(30, words // 2)), min_length=15, do_sample=False, truncation=True)
    return result[0]["summary_text"]
