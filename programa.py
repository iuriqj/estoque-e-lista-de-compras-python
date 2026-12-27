import os
from dataclasses import dataclass

#As estruturas (structs)
@dataclass
class Produto:
    nome: str
    marca: str
    qnt_fardo: int
    fardos: int
    num_total: int
    preco: float

@dataclass
class Pedido:
    nome: str
    marca: str
    qnt: int
    preco: float

#As funções
def limpa_tela(): #Função para limpar a tela
    os.system('cls' if os.name == 'nt' else 'clear') #cls se for Windows e clear para Linux/MAC

# Retorna a posição (índice) do produto no estoque, ou -1 se não encontrar
def localiza(estoque: list[Produto], nome: str, marca: str) -> int:
    nome_busca = nome.strip().lower()
    marca_busca = marca.strip().lower()

    for i, produto in enumerate(estoque):
        if produto.nome.lower() == nome_busca and produto.marca.lower() == marca_busca:
            return i

    return -1

#Funções auxiliares da função cadastrar
#Garante que as quantidades de produtos por fardos e o número de fardos seja positivo
def quantidade(mensagem: str) -> int:
    while True: #Laço de repetição para evitar valores inadequados
        try:
            num = int(input(mensagem))

            if num <= 0:
                print("\n\tErro: o valor deve ser maior que zero.")
                continue

            return num

        except ValueError:
            print("\n\tErro: digite apenas números inteiros.")

#Garante que o preço seja numérico e positivo
def valor(mensagem: str) -> float:
    while True:
        try:
            texto = input(mensagem).replace(",", ".")
            num = float(texto)
            if num <= 0:
                print("\n\tErro: o preço deve ser maior que zero.")
                continue
            return num
        except ValueError:
            print("\n\tErro: digite um número válido.")

#Garante que os nomes e marcas não sejam espaços vazios
def frases(mensagem: str) -> str:
    while True:
        texto = input(mensagem).strip()
        if not texto:
            print("\n\tErro: este campo não pode ficar vazio.")
            continue
        return texto

#Realiza o cadastro individual de produtos com suas caracteristicas e quantidades
def cadastrar(estoque: list[Produto]):
    limpa_tela()

    print(f"\n\tCADASTRO (Posição {len(estoque)})\n")

    nome = frases("\n\tInforme o nome do produto: ")
    marca = frases("\n\tInforme a marca do produto: ")

    # Verifica se já existe o produto com a marca dita no estoque
    ps = localiza(estoque, nome, marca)

    if ps != -1:
        print(f"\n\tErro: '{nome}' ({marca}) já está cadastrado na posição [{pos}].")
        input("\n\tPressione Enter para retornar ao menu.")

        return

    qnt_fardo = quantidade("\n\tInforme a quantidade por fardo do produto: ")
    fardos = quantidade("\n\tInforme a quantidade de fardos recebidos: ")
    preco = valor("\n\tInforme o preço do produto: R$ ")

    num_total = qnt_fardo * fardos

    novo_produto = Produto(
        nome=nome,
        marca=marca,
        qnt_fardo=qnt_fardo,
        fardos=fardos,
        num_total=num_total,
        preco=preco
    )

    estoque.append(novo_produto)

    print(f"\n\t'{nome}' cadastrado na posição [{len(estoque) - 1}] com sucesso!")
    input("\nPressione Enter para retornar ao menu.")


def listar_estoque(estoque: list[Produto]):

def localiza_estoque(estoque: list[Produto]):

def alt_qnt_estoque(estoque: list[Produto]):

def alt_valor_estoque(estoque: list[Produto]):

def excluir_estoque(estoque: list[Produto]):

def menu_caixa(estoque: list[Produto]):

def adicionar(estoque: list[Produto], caixa: list[Pedido]):

def listar_caixa(estoque: list[Produto], caixa: list[Pedido]):

def remover(estoque: list[Produto], caixa: list[Pedido]):

def nota_fiscal(caixa: list[Pedido]):

def menu_estoque():
    estoque: list(Produto) = []

    while True:
        limpa_tela()

        try:
            op = int(input("\n\t\tESTOQUE\n\t1 - CADASTRAR\n\t2 - LISTAR ESTOQUE\n\t3 - LOCALIZAR NO ESTOQUE\n\t4 - ALTERAR QUANTIDADES\n\t5 - ALTERAR PREÇO\n\t6 - REMOVER DO ESTOQUE\n\t7 - INICIAR CAIXA\n\t0 - SAIR"))

        except ValueError:
            print("\n\tErro: digite apenas o número da opção.")
            input("\n\tPressione Enter para retornar ao menu.")

            continue

        limpa_tela()

        match op:
            case 1:
                cadastrar(estoque)
            case 2:
                listar_estoque(estoque)
            case 3:
                localiza_estoque(estoque)
            case 4:
                alt_qnt_estoque(estoque)
            case 5:
                alt_valot_estoque(estoque)
            case 6:
                excluir_estoque(estoque)
            case 7:
                menu_caixa(estoque)
            case 0:
                print("\n\tSaindo...\n")
                input("\nPressione ENTER para encerrar.")

                limpa_tela()

                break
            case _:
                print("\n\tAlternativa inválida.\n")
                input("\nPressione Enter para retornar ao menu.")

                limpa_tela()

#Ponto de entrada (equivalente ao int main() do C)
if __name__ == "__main__":
    menu_estoque()
