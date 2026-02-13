from flask import Flask, request, jsonify, session
from flask import render_template_string

app = Flask(__name__)
app.secret_key = "kimson_secret_key"

# Store conversation memory
conversation_history = []

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Kimson AI</title>
        <style>
            body {
                font-family: Arial;
                background: #0f172a;
                color: white;
                text-align: center;
                padding-top: 40px;
            }
            h1 {
                color: #38bdf8;
            }
            #chatbox {
                width: 80%;
                max-width: 600px;
                margin: auto;
                background: #1e293b;
                padding: 20px;
                border-radius: 10px;
                min-height: 250px;
                text-align: left;
                overflow-y: auto;
            }
            input {
                width: 70%;
                padding: 10px;
                border-radius: 5px;
                border: none;
            }
            button {
                padding: 10px 15px;
                background: #38bdf8;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }
            .user { color: #facc15; }
            .ai { color: #4ade80; }
        </style>
    </head>
    <body>
        <h1>🔥 Kimson AI</h1>
        <div id="chatbox"></div>
        <br>
        <input id="user_input" placeholder="Type message...">
        <button onclick="sendMessage()">Send</button>

        <script>
            function sendMessage() {
                let message = document.getElementById("user_input").value;
                let chatbox = document.getElementById("chatbox");

                if (message.trim() === "") return;

                chatbox.innerHTML += "<p class='user'><b>You:</b> " + message + "</p>";

                fetch("/chat", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({message: message})
                })
                .then(response => response.json())
                .then(data => {
                    chatbox.innerHTML += "<p class='ai'><b>AI:</b> " + data.reply + "</p>";
                    chatbox.scrollTop = chatbox.scrollHeight;
                    document.getElementById("user_input").value = "";
                });
            }
        </script>
    </body>
    </html>
    """

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data["message"]

    conversation_history.append(("User", user_message))

    # Simple AI Logic
    message = user_message.lower()

    if "hello" in message:
        reply = "Hello 👋 I'm Kimson AI. How can I help you?"
    elif "who are you" in message:
        reply = "I am Kimson AI, your custom-built assistant."
    elif "how are you" in message:
        reply = "I'm running perfectly 🚀 What about you?"
    elif "your name" in message:
        reply = "My name is Kimson AI."
    else:
        reply = "Interesting 🤔 Tell me more."

    conversation_history.append(("AI", reply))

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
