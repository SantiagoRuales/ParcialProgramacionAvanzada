from flask import Flask
from src.controllers.controller import links_c

app = Flask(__name__, template_folder="src/templates")
app.secret_key = "acortador_secret_key_2025"

app.register_blueprint(links_c)

if __name__ == "__main__":
    app.run(debug=True)
