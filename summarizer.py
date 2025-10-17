# summarizer.py

from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
from transformers import pipeline

# 🔁 Translation: Kannada ➡️ English
def translate_kannada_to_english(text):
    model_name = "facebook/m2m100_418M"
    tokenizer = M2M100Tokenizer.from_pretrained(model_name)
    model = M2M100ForConditionalGeneration.from_pretrained(model_name)

    tokenizer.src_lang = "kn"  # Kannada
    encoded = tokenizer(text, return_tensors="pt", truncation=True)

    generated_tokens = model.generate(**encoded, forced_bos_token_id=tokenizer.get_lang_id("en"))
    translated_text = tokenizer.decode(generated_tokens[0], skip_special_tokens=True)
    return translated_text

# 🧠 Summarization (English)
def summarize_english_text(text):
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    summary = summarizer(text, max_length=130, min_length=30, do_sample=False)
    return summary[0]['summary_text']
