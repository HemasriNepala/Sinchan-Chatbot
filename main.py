from flask import Flask, request, render_template, jsonify
from google import genai

# Setup the Client
client = genai.Client(api_key="")

app = Flask(__name__)

@app.route('/')
def home():
    # This looks for index.html inside the /templates folder
    return render_template('index.html')

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        prompt = data.get("message")
        
        # Calling the Gemini API
        # Note: used 'gemini-1.5-flash' as it is the current standard
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        
        # Return the response as JSON
        return jsonify({"reply": response.text})
    
    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(port=8000, debug=True)