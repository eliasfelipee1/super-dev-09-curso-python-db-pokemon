from fastapi import APIRouter


router = APIRouter()


@router.get("/mensagem")
def mensagem():
    """Rota para uma mensagem de boas vindas"""
    return {"mensagem": "Ola mundo"}


# Query params: numero1 numero2
# http://localhost:8000/calculadora/somar?numero1=2&numero2=5
@router.get("/calculadora/somar")
def somar(numero1: int , numero2: int):
    soma = numero1 + numero2
    return {
        "Resultado": soma
    }


@router.get("/calculadora/imc")
def calcular_imc(peso: float, altura: float):
    imc = peso / altura ** 2

    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"

    return {
        "peso": peso,
        "altura": altura,
        "imc": round(imc, 2),
        "classificacao": classificacao
    }



#0. Criar endpoint /concatenar
#    Recebe nome e sobrenome
#    Retorna o nome completo do usuario

# 0. http://localhost:8000/concatenar?nome=Joao&sobrenome=Silva
@router.get("/concatenar")
def nome_completo(nome: str, sobrenome: str):
    resultado = f"{nome} {sobrenome}"
    return {
        "Resultado": resultado
    }


# 1. Criar endpoint /calcular/desconto
#    Recebe o preco e percentual como query params
#    Calcular o valor do desconto
#    Retornar o preço, percentual, valor do desconto e valor com desconto

# 1. http://localhost:8000/calcular/desconto?preco=100&percentual=10
@router.get("/calcular/desconto")
def calcular_desconto(preco: float, percentual: float):
    valor_desconto = preco * (percentual / 100)
    valor_com_desconto = preco - valor_desconto

    return {
        "preco": preco,
        "percentual": percentual,
        "valor_desconto": round(valor_desconto, 2),
        "valor_com_desconto": round(valor_com_desconto, 2)
    }


# 2. Criar endpoint /calcular/media
#     Recebe nota 1, nota 2, nota 3 e nota 4
#     Calcular a media
#     Retornar as notas e a media

# 2. http://localhost:8000/calcular/media?nota1=8&nota2=7&nota3=9&nota4=6
@router.get("/calcular/media")
def calcular_media(nota1: float, nota2: float, nota3: float, nota4: float):
    media = (nota1 + nota2 + nota3 + nota4) / 4

    return {
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "nota4": nota4,
        "media": round(media, 2)
    }
