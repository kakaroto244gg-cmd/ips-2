from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)

# Usuário e senha de teste
usuario_correto = "admin"
senha_correta = "1234"

# Guarda tentativas por IP
tentativas = {}

pagina = """
<!DOCTYPE html>
<html>
<head>
    <title>Login Seguro</title>
</head>
<body>

<h1>Sistema de Login</h1>

<form method="POST">

    Usuário:
    <input type="text" name="usuario">
    <br><br>

    Senha:
    <input type="password" name="senha">
    <br><br>

    <button type="submit">Entrar</button>

</form>

<h3>{{ mensagem }}</h3>

</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def login():

    mensagem = ""

    if request.method == "POST":

        usuario = request.form["usuario"]
        senha = request.form["senha"]

        # Pega o IP de quem acessou
        ip = request.remote_addr


        if usuario == usuario_correto and senha == senha_correta:

            mensagem = "Login realizado com sucesso!"

            # zera tentativas após entrar
            tentativas[ip] = 0


        else:

            # cria contador para IP novo
            if ip not in tentativas:
                tentativas[ip] = 0


            tentativas[ip] += 1

            mensagem = "Usuário ou senha incorretos!"


            # salva no log
            with open("logs.txt", "a") as arquivo:

                arquivo.write(
                    f"""
========================
Data: {datetime.now()}
IP: {ip}
Usuário tentado: {usuario}
Tentativa: {tentativas[ip]}
========================

"""
                )


            # alerta após 3 erros
            if tentativas[ip] >= 3:

                mensagem = "⚠️ Muitas tentativas! IP registrado."

                print(
                    f"""
⚠️ ALERTA DE SEGURANÇA

Possível brute force detectado!
IP: {ip}
Tentativas: {tentativas[ip]}

"""
                )


    return render_template_string(
        pagina,
        mensagem=mensagem
    )


app.run(host="0.0.0.0", port=5000)