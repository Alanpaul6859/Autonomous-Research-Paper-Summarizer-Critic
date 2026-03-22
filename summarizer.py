from transformers import pipeline

summarizer = pipeline("summarization")

def generate_summary(text):
    return summarizer(text[:2000], max_length=150, min_length=40, do_sample=False)[0]['summary_text']
