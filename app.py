
from flask import Flask, render_template, request

app = Flask(__name__)

# =====================================
# FILMES
# =====================================

filmes = [
    {
        "nome": "Horizonte",
        "genero": "Aventura",
        "imagem": "Horizonte.png"
    },
    {
        "nome": "O Vigilante",
        "genero": "Comédia e Aventura",
        "imagem": "Vigilante.png"
    },
    {
        "nome": "Manobra",
        "genero": "Animação",
        "imagem": "Manobra.png"
    }
]

# CATALOGO COM 10 CARDS
catalogo = filmes + [filmes[2]] * 7

# =====================================
# HORARIOS
# =====================================

horarios = ["15:00", "18:30", "21:00"]

# =====================================
# PRECOS
# =====================================

precos = {
    "Inteira": 30.00,
    "Meia": 15.00,
    "3D": 40.00,
    "VIP": 50.00
}

# =====================================
# FORMAS DE PAGAMENTO
# =====================================

pagamentos = ["PIX", "Cartão"]

# =====================================
# ASSENTOS
# =====================================

assentos = []

for fileira in ["A", "B", "C", "D"]:
    for numero in range(1, 6):
        assentos.append(fileira + str(numero))

# =====================================
# HISTORICO DE COMPRAS
# =====================================

compras = []


# =====================================
# FUNCAO PARA MOSTRAR A PAGINA
# =====================================

def mostrar_pagina(mensagem="", sucesso=True):

    return render_template(
        "index.html",
        filmes=filmes,
        catalogo=catalogo,
        horarios=horarios,
        precos=precos,
        pagamentos=pagamentos,
        assentos=assentos,
        compras=compras,
        mensagem=mensagem,
        sucesso=sucesso
    )


# =====================================
# PAGINA INICIAL
# =====================================

@app.route("/")
def inicio():
    return mostrar_pagina()


# =====================================
# REALIZAR COMPRA E VALIDAR DADOS
# =====================================

@app.route("/comprar", methods=["POST"])
def comprar():

    # RECEBER INFORMACOES DO FORMULARIO
    filme_escolhido = request.form.get("filme", "")
    horario = request.form.get("horario", "")
    ingresso = request.form.get("ingresso", "")
    assento = request.form.get("assento", "")
    pagamento = request.form.get("pagamento", "")

    # VALIDAR CAMPOS VAZIOS
    if not filme_escolhido or not horario or not ingresso or not assento or not pagamento:
        return mostrar_pagina(
            "Preencha todos os campos!",
            False
        )

    # VALIDAR NUMERO DO FILME
    if not filme_escolhido.isdigit():
        return mostrar_pagina(
            "Número de filme inválido!",
            False
        )

    numero_filme = int(filme_escolhido)

    if numero_filme < 0 or numero_filme >= len(filmes):
        return mostrar_pagina(
            "Filme não encontrado!",
            False
        )

    # VALIDAR HORARIO
    if horario not in horarios:
        return mostrar_pagina(
            "Horário inválido!",
            False
        )

    # VALIDAR TIPO DE INGRESSO
    if ingresso not in precos:
        return mostrar_pagina(
            "Tipo de ingresso inválido!",
            False
        )

    # VALIDAR PAGAMENTO
    if pagamento not in pagamentos:
        return mostrar_pagina(
            "Forma de pagamento inválida!",
            False
        )

    # VALIDAR ASSENTO
    if assento not in assentos:
        return mostrar_pagina(
            "Assento inválido ou já reservado!",
            False
        )

    # OBTER DADOS DA COMPRA
    filme = filmes[numero_filme]["nome"]
    valor = precos[ingresso]

    # CRIAR DICIONARIO DA COMPRA
    compra = {
        "filme": filme,
        "horario": horario,
        "ingresso": ingresso,
        "assento": assento,
        "pagamento": pagamento,
        "valor": valor
    }

    # GUARDAR COMPRA
    compras.append(compra)

    # REMOVER ASSENTO RESERVADO
    assentos.remove(assento)

    # CONFIRMAR COMPRA
    return mostrar_pagina(
        "Compra realizada com sucesso!",
        True
    )


# =====================================
# INICIAR SERVIDOR
# =====================================

if __name__ == "__main__":
    app.run(debug=True)
