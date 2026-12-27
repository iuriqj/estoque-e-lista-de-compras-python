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

#Funções auxiliares
# Retorna a posição (índice) do produto no estoque, ou -1 se não encontrar
def localiza(estoque: list[Produto], nome: str, marca: str) -> int:
    nome_busca = nome.strip().lower()
    marca_busca = marca.strip().lower()

    for i, produto in enumerate(estoque):
        if produto.nome.lower() == nome_busca and produto.marca.lower() == marca_busca:
            return i

    return -1

# Retorna a posição (índice) do produto no caixa, ou -1 se não encontrar
def localiza_caixa(caixa: list[Pedido], nome: str, marca: str) -> int:
    nome_busca = nome.strip().lower()
    marca_busca = marca.strip().lower()

    for i, pedido in enumerate(caixa):
        if pedido.nome.lower() == nome_busca and pedido.marca.lower() == marca_busca:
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
        print(f"\n\tErro: '{nome}' ({marca}) já está cadastrado na posição [{ps}].")
        input("\n\tPressione ENTER para retornar ao menu.")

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
    input("\nPressione ENTER para retornar ao menu.")


def listar_estoque(estoque: list[Produto]):
    limpa_tela()

    print("\n\tLISTA DO ESTOQUE\n")

    # evita erro de iteração caso o estoque esteja vazio
    if not estoque:
        print("\tEstoque vazio.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    # percorre com índice para exibir a posição do produto no estoque
    for i, p in enumerate(estoque):
        status = "ESGOTADO" if p.num_total <= 0 else "DISPONÍVEL"
        print(f"\t[{i}] {p.nome} ({p.marca}) | "f"Fardos: {p.fardos} x {p.qnt_fardo} = {p.num_total} un | "f"R$ {p.preco:.2f} | {status}")
    input("\n\tPressione ENTER para retornar ao menu.")

def localiza_estoque(estoque: list[Produto]):
    limpa_tela()

    print("\n\tLOCALIZAR NO ESTOQUE\n")

    if not estoque:
        print("\n\tEstoque vazio.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    nome = frases("\n\tInforme o nome do produto: ")
    marca = frases("\n\tInforme a marca do produto: ")
    pos = localiza(estoque, nome, marca)

    if pos == -1:
        print("\n\tProduto não encontrado no estoque.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    produto = estoque[pos]

    status = "ESGOTADO" if produto.num_total <= 0 else "DISPONÍVEL"
    print(f"\n\tProduto encontrado na posição [{pos}]:")
    print(f"\t{produto.nome} ({produto.marca}) | Fardos: {produto.fardos} x {produto.qnt_fardo} = {produto.num_total} un | R$ {produto.preco:.2f} | {status}")
    input("\n\tPressione ENTER para retornar ao menu.")

def alt_qnt_estoque(estoque: list[Produto]):
    limpa_tela()

    print("\n\tALTERAR QUATIDADES\n")

    if not estoque:
        print("\tEstoque vazio.")
        input("\n\tPressione ENTER para retornar ao menu")

        return

    nome = frases("\n\tInforme o nome do produto: ")
    marca = frases("\n\tInforme a marca do produto: ")
    ps = localiza(estoque, nome, marca)

    if ps == -1:
        print("\n\tProduto não encontrado no estoque.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    try:

        op = int(input("\n\t1 - ALTERAR A QUANTIDADE POR FARDO\n\t2 - ALTERAR O NÚMERO DE FARDOS EM ESTOQUE\n\tAlternativa: "))

    except ValueError:

        print("\n\tErro: digite apenas o número da opção.")
        input("\n\tPressione ENTER para retornar ao menu.")

    limpa_tela()

    match op:
        case 1:
            novo_qnt = quantidade("\n\tInforme a quantidade por fardo do produto: ")

            estoque[ps].qnt_fardo = novo_qnt
            estoque[ps].num_total = estoque[ps].qnt_fardo * estoque[ps].fardos

            print(f"\n\tQuantidade por fardo de '{estoque[ps].nome}' atualizado para {novo_qnt} com sucesso!")
            input("\n\tPressione ENTER para retornar ao menu.")
        case 2:
            novo_qnt = quantidade("\n\tInforme a nova quantidade de fardos: ")

            estoque[ps].fardos = novo_qnt
            estoque[ps].num_total = estoque[ps].qnt_fardo * estoque[ps].fardos

            print(f"\n\tQuantidade de fardos de '{estoque[ps].nome}' atualizado para {novo_qnt} com sucesso!")
            input("\n\tPressione ENTER para retornar ao menu.")
        case _:
            print("\n\tAlternativa inválida.")
            input("\n\tPressione ENTER para retornar ao menu.")


def alt_valor_estoque(estoque: list[Produto]):
    limpa_tela()

    print("\n\tALTERAR PREÇO\n")

    if not estoque:
        print("\tEstoque vazio.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    nome = frases("\n\tInforme o nome do produto: ")
    marca = frases("\n\tInforme a marca do produto: ")
    pos = localiza(estoque, nome, marca)

    if pos == -1:
        print("\n\tProduto não encontrado no estoque.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    novo_preco = valor("\n\tInforme o novo preço do produto: R$ ") # Valida número positivo (aceita vírgula)

    estoque[pos].preco = novo_preco

    print(f"\n\tPreço de '{estoque[pos].nome}' atualizado para R$ {novo_preco:.2f} com sucesso!")
    input("\n\tPressione ENTER para retornar ao menu.")

def excluir_estoque(estoque: list[Produto]):
    pass

def menu_caixa(estoque: list[Produto]):
    # Carrinho local de sessão atual do caixa (reinicia ao abrir o menu do caixa)
    caixa: list[Pedido] = []

    if not estoque:
        print("\n\tEstoque vazio. Sem produtos para por no caixa.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    while True:
        limpa_tela()
        try:

            op = int(input("\n\t\tCAIXA\n\t1 - ADICIONAR PRODUTO\n\t2 - LISTAR CAIXA\n\t3 - REMOVER PRODUTO\n\t4 - NOTA FISCAL\n\t0 - VOLTAR AO ESTOQUE\n\tAlternativa: "))

        except ValueError:

            print("\n\tErro: digite apenas o número da opção.")
            input("\n\tPressione ENTER para retornar ao menu.")

            continue

        limpa_tela()

        match op:
            case 1:
                adicionar(estoque, caixa)
            case 2:
                listar_caixa(caixa)
            case 3:
                remover(estoque, caixa)
            case 4:
                nota_fiscal(caixa)
            case 0:
                print("\n\tSaindo...\n")
                input("\nPressione ENTER para retornar ao menu.")

                limpa_tela()

                break
            case _:
                print("\n\tAlternativa inválida.")
                input("\n\tPressione ENTER para retornar ao menu.")

def adicionar(estoque: list[Produto], caixa: list[Pedido]):
    pass

def listar_caixa(caixa: list[Pedido]):
    limpa_tela()

    print("\n\tLISTA DO CAIXA\n")

    # evita erro de iteração caso o caixa esteja vazio
    if not caixa:
        print("\tCaixa vazio.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    # percorre com índice para exibir a posição do produto no caixa
    for i, pedido in enumerate(caixa):
        print(f"\t[{i}] {pedido.nome} ({pedido.marca}) | "f" {pedido.qnt} un | "f"R$ {pedido.preco:.2f}")

    input("\n\tPressione ENTER para retornar ao menu.")


def remover(estoque: list[Produto], caixa: list[Pedido]):
    limpa_tela()

    print("\n\tLISTA DO CAIXA\n")

    # evita erro de caso o caixa esteja vazio
    if not caixa:
        print("\tCaixa vazio.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    nome = frases("\n\tInforme o nome do produto: ")
    marca = frases("\n\tInforme a marca do produto: ")
    ps = localiza_caixa(caixa, nome, marca)

    if ps == -1:
        print("\n\tProduto não encontrado no caixa.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    pos = localiza(estoque, nome, marca)

    estoque[pos].num_total += caixa[ps].qnt
    estoque[pos].fardos = estoque[pos].num_total // estoque[pos].qnt_fardo

    #Remove o item da lista do caixa
    caixa.pop(ps)

    print("\n\tProduto removido do caixa com sucesso!\n")
    input("\n\tPressione ENTER para retornar ao menu.")

def nota_fiscal(caixa: list[Pedido]):
    limpa_tela()

    print("\n\tNOTA FISCAL\n")

    if not caixa:
        print("\tNenhum item no carrinho.")
        input("\n\tPressione ENTER para retornar ao menu.")

        return

    total = 0.0

    for pedido in caixa:
        subtotal = pedido.qnt * pedido.preco
        total += subtotal

        print(f"\t{pedido.nome} ({pedido.marca}) - {pedido.qnt} x R$ {pedido.preco:.2f} = R$ {subtotal:.2f}")

    print(f"\n\tTOTAL: R$ {total:.2f}")
    input("\n\tPressione ENTER para retornar ao menu.")

def menu_estoque():
    estoque: list[Produto] = []

    while True:
        limpa_tela()

        try:
            op = int(input("\n\t\tESTOQUE\n\t1 - CADASTRAR\n\t2 - LISTAR ESTOQUE\n\t3 - LOCALIZAR NO ESTOQUE\n\t4 - ALTERAR QUANTIDADES\n\t5 - ALTERAR PREÇO\n\t6 - REMOVER DO ESTOQUE\n\t7 - INICIAR CAIXA\n\t0 - SAIR\n\tAlternativa: "))
        except ValueError:
            print("\n\tErro: digite apenas o número da opção.")
            input("\n\tPressione ENTER para retornar ao menu.")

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
                alt_valor_estoque(estoque)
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
                input("\nPressione ENTER para retornar ao menu.")

                limpa_tela()

#Ponto de entrada (equivalente ao int main() do C)
if __name__ == "__main__":
    menu_estoque()
