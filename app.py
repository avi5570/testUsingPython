from flask import Flask, render_template_string, request
import cohere

app = Flask(__name__)

# Your Cohere API key
COHERE_API_KEY = "Hy7iyUG14kw5GlZCglH1c9wkrn7eKbB0bKcUFGLH"
co = cohere.Client(COHERE_API_KEY)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
  <title>AI Search with Cohere</title>
  <style>
    body { font-family: Arial; margin: 40px; }
    textarea { width: 100%; height: 200px; resize: none; overflow-y: scroll; }
    input { width: 80%; padding: 10px; }
    button { padding: 10px 20px; }
  </style>
</head>
<body>
  <h2>AI Search App</h2>
  <form method="POST">
    <input type="text" name="query" placeholder="Enter your search text" required>
    <button type="submit">Search</button>
  </form>
  {% if response %}
    <h3>AI Response:</h3>
    <textarea readonly rows="10">{{ response|e }}</textarea>
  {% endif %}
</body>
</html>
"""

def query_cohere(prompt):
    try:
        resp = co.chat(
            model="command-a-03-2025",  # latest command-chat model [1](https://docs.cohere.com/docs/models)[2](https://docs.cohere.com/changelog)
            message=prompt
        )
        return resp.text.strip()
    except Exception as e:
        return f"Error: {e}"

@app.route("/", methods=["GET", "POST"])
def home():
    ai_response = None
    if request.method == "POST":
        user_query = request.form.get("query")
        ai_response = query_cohere(user_query)
    return render_template_string(HTML_TEMPLATE, response=ai_response)

if __name__ == "__main__":
    app.run(debug=True)