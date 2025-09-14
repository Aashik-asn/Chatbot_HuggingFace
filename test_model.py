from transformers import pipeline

# Load the question-answering pipeline with a pretrained model
qa_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

# Define context (knowledge base text about TNPL)
context = """
Tamil Nadu Newsprint and Papers Limited (TNPL) was established in 1979 by the Tamil Nadu government.
The company produces paper using bagasse as a raw material. The head office is located in Guindy, Chennai.
Products include writing paper, packaging board, and cement from lime sludge. Major plants are in Karur and Trichy districts.
"""

# Ask a question based on the context
question = "When was TNPL established?"

# Run the model
result = qa_pipeline(question=question, context=context)

# Print the answer
print("Answer:", result['answer'])
