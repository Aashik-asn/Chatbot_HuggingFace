from transformers import pipeline

# Load a Question Answering model
qa_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

# TNPL context for the model to search answers in
context = """
Tamil Nadu Newsprint and Papers Limited (TNPL) was established by the Government of Tamil Nadu in 1979.
It uses bagasse (sugarcane residue) as the primary raw material to produce paper and paperboards.
The manufacturing units are located in Kagithapuram (Karur District) and Mondipatti (Trichy District).
TNPL products include printing and writing paper, packaging boards, and cement made from lime sludge.
The head office is in Guindy, Chennai. TNPL is known for eco-friendly production and sustainability initiatives.
"""

# Ask a test question
question = "Where is TNPL's head office located?"

# Run the model
response = qa_pipeline(question=question, context=context)

# Show result
print("Answer:", response["answer"])