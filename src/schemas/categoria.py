from dataclasses import dataclass

# Representar a tabela do banco de dados
@dataclass
class Categoria:
    id: int
    nome: str

# Representar o dado categoria que veio no payload da request realizada
@dataclass
class CategoriaCadastro:
    nome: str


@dataclass
class CategoriaEditar:
    nome: str
    


# CTA => Call To Action

