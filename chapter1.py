text = """Dear Amazon, last week I ordered an Optimus Prime action figure from your online store in Germany. Unfortunately, when I opened the package, I discovered to my horror that I had been sent an action figure of Megatron instead! As a lifelong enemy of the Decepticons, I hope you can understand my dillema. To resolve the issue, I demand an exchange of Megatron for the Optimus Prime figure I ordered. Enclosed are copies of my records concerning this purchase. I expect to hear from you soon. Sincerely, Bumblebee."""

from transformers import pipeline
import pandas as pd

# classifier = pipeline("text-classification")
# result = classifier(text)
# print(pd.DataFrame(result))

# ner_tagger = pipeline("ner", aggregation_strategy="simple")
# result = ner_tagger(text)
# print(pd.DataFrame(result))

# reader = pipeline("question-answering")
# question = "What does the customer want?"
# result = reader(question=question, context=text)
# print(pd.DataFrame([result]))

# summarizer = pipeline("summarization")
# result = summarizer(text, max_length=45, clean_up_tokenization_spaces=True)
# print(result[0])

# translator = pipeline("translation_en_to_de", model="Helsinki-NLP/opus-mt-en-de")
# result = translator(text, clean_up_tokenization_spaces=True, min_length=100)
# print(result[0]['translation_text'])

generator = pipeline("text-generation")
response =  "Dear Bumblebee, I am sorry to hear that your order was mixed up."
prompt = text + "\n\nCustomer service response:\n" + response
result = generator(prompt, max_length=200)
print(result[0]['generated_text'])