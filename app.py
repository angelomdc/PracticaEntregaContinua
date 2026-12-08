import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hola Mundo - CI/CD Exitoso</h1>
    <h2>Practica de Entrega Continua - DevOps</h2>
    <p>Aplicacion desplegada automaticamente mediante CI/CD.</p>
    <p>GitHub Actions + Docker Hub + Render</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

