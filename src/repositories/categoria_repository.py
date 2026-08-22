

from typing import List

from src.database.conexao import conectar
from src.schemas.categoria import Categoria


def consultar_todos() -> List[Categoria]:
    # `with` garante que a conexao com o banco de dados seja fechada,
    # independente se deu algum erro ou nao. caso contrario cada requisicao
    # deixaria uma conexao aberta
    with conectar() as conexao:
        with conexao.cursor() as cursor:
         cursor.execute("SELECT id, nome FROM categorias")
         registros = cursor.fetchall()


    categorias = []
    for registros in registros:
        categoria = Categoria(id=registros["id"], nome=registros["nome"])
        categoria.append(categoria)
    return categorias




