from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="distilgpt2"
)

result = generator(
    "Write a professional email about a meeting:",
    max_length=100
)

print(result[0]["generated_text"])