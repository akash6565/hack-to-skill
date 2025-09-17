from vertexai.generative_models import GenerativeModel

model = GenerativeModel("gemini-2.0-flash-001")
response = model.generate_content("Tell me a joke in Hinglish")
print(response.text)