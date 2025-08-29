from flask import Flask, render_template
from datetime import datetime, timedelta
from flask_moment import Moment  # 1. Adiciona a importação da extensão

app = Flask(__name__)
moment = Moment(app)  # 2. Inicializa o Flask-Moment

# Rota principal
@app.route("/")
def home():
    # 3. Passa o objeto datetime atual para o template
    return render_template('index.html', current_time=datetime.utcnow())

# Rota da página do usuário
@app.route("/user/<username>")
def user(username):
    # Nome fixo conforme seu exemplo
    display_name = "Cauã" if username == "Cauã" else username
    return render_template("user.html", username=display_name)

# Página 404 personalizada
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == '__main__':
    app.run(debug=True)
