<h1>Chatbot: Question Answering with Hugging Face (DistilBERT)</h1>

<p>
  This project demonstrates how to build a simple <b>Question-Answering Chatbot</b> using the Hugging Face Transformers model 
  <code>distilbert-base-cased-distilled-squad</code>.  
  The chatbot uses <b>Flask</b> as a backend, <b>PostgreSQL</b> for context storage (if extended), and a minimal frontend 
  with <b>HTML + CSS only</b> (no JavaScript).  
</p>

<hr>

<h2>1. Model</h2>

<p>
  The model used is <code>distilbert-base-cased-distilled-squad</code>, a lightweight version of BERT fine-tuned on the SQuAD dataset.  
  It is optimized for <b>extractive question answering</b>.
</p>

<hr>

<h2>2. Requirements</h2>

<p>Install dependencies before running the project:</p>

<pre>
pip install torch
pip install transformers
pip install flask
pip install flask-cors
</pre>

<hr>

<h2>3. Project Files</h2>

<ul>
  <li><b>app.py</b> → Flask backend application</li>
  <li><b>templates/index.html</b> → Frontend form for context &amp; question input</li>
  <li><b>static/style.css</b> → Styling for the frontend</li>
  <li><b>tnpl-text.txt</b> → Contains the reference context (TNPL text) used by the chatbot</li>
  <li><b>README.md</b> → Documentation</li>
</ul>

<hr>

<h2>4. How It Works</h2>

<ol>
  <li>The user enters a <b>question</b> into the chatbot interface.</li>
  <li>The application loads the <b>context</b> from <code>tnpl-text.txt</code>.</li>
  <li>The Hugging Face <b>DistilBERT QA pipeline</b> processes the input.</li>
  <li>The predicted <b>answer</b> is returned and displayed on the frontend.</li>
</ol>

<hr>

<h2>5. Running the Project</h2>

<p>Start the Flask application:</p>

<pre>
python app.py
</pre>

<p>
Then open your browser at <code>http://127.0.0.1:5000</code> to access the chatbot interface.
</p>

<hr>

<h2>6. Notes</h2>

<ul>
  <li>This is a <b>learning project</b> to understand Hugging Face QA models with Flask.</li>
  <li>Frontend is built with only <b>HTML and CSS</b> (no JavaScript).</li>
  <li>The context is loaded from <code>tnpl-text.txt</code>. You can replace this file with any text you want to use as the knowledge base.</li>
  <li><b>Flask-CORS</b> is included for safe cross-origin requests (useful if the project is extended with an external frontend).</li>
  <li>For production, consider using Gunicorn/NGINX or deploying to Hugging Face Spaces.</li>
</ul>
