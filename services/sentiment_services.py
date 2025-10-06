from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

model_name = "clapAI/modernBERT-base-multilingual-sentiment"
tokenizer = AutoTokenizer.from_pretrained(model_name, force_download=True)
model = AutoModelForSequenceClassification.from_pretrained(model_name, force_download=True)

def analize_content(content):
    sentiment_pipeline = pipeline("sentiment-analysis", model=model, tokenizer=tokenizer)
    result = sentiment_pipeline(content)[0]
    return result['label']