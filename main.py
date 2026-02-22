from flask import Flask
import random

app = Flask(__name__)

@app.route('/')
def home():
    numero = random.randint(1, 1000)
    return f"APPLICATION MODIFIÉE <br> Nouveau numéro : {numero}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
