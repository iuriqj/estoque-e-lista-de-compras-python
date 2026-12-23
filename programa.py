import os
from dataclasses import dataclass

# 1. As estruturas (structs)
@dataclass
class Produto:
    nome: str
    marca: str
    qnt_fardo: int
    fardos: int
    num_total: int
    preco: float

# 2. As funções
def limpa_tela(): #Função para limpar a tela
    os.system('cls' if os.name == 'nt' else 'clear') #cls se for Windows e clear para Linux/MAC

def cadastrar():

def listar_estoque():

def localiza_estoque():

def alt_qnt_estoque():

def alt_valor_estoque():

def excluir_estoque():

def menu_caixa():

def adicionar():

def listar_caixa():

def remover():

def nota_fiscal():

def menu_estoque():
    estoque = []

    while True:
        op = int(input("\n\t\tESTOQUE\n\t1 - CADASTRAR\n\t2 - LISTAR ESTOQUE\n\t3 - LOCALIZAR NO ESTOQUE\n\t4 - ALTERAR QUANTIDADES\n\t5 - ALTERAR PREÇO\n\t6 - REMOVER DO ESTOQUE\n\t7 - INICIAR CAIXA\n\t0 - SAIR"))

        limpa_tela()

        match op:
            case 1:
                cadastrar()
            case 2:
                listar_estoque()
            case 3:
                localiza_estoque()
            case 4:
                alt_qnt_estoque()
            case 5:
                alt_valot_estoque()
            case 6:
                excluir_estoque()
            case 7:
                menu_caixa()
            case 0:
                print("\n\tSaindo...\n")
                input("\nPressione ENTER para encerrar.")

                limpa_tela()

                break
            case _:
                print("\n\tAlternativa inválida.\n")
                input("\nPressione Enter para retornar ao menu.")

                limpa_tela()

# 3. Ponto de entrada (equivalente ao int main() do C)
if __name__ == "__main__":
    menu_estoque()
