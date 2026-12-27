# estoque e lista de compras python

**Integrantes:** Arthur Passos e Iuri Araujo  
Projeto básico desenvolvido para treinamento de Python, com o intuito de realizar o controle de estoque e frente de caixa, incluindo cadastro de produtos, consulta de disponibilidade e validação de quantidades no momento da venda.

## Objetivo

- **Estoque dinâmico:** cadastrar produtos, listar itens, alterar quantidades, atualizar valores e remover produtos.
- **Caixa dinâmico:** permitir a venda apenas de produtos válidos e informar o estado atual de cada item (se está cadastrado, se está esgotado e se a quantidade solicitada está disponível em estoque).

## Funcionalidades básicas da versão atual

### Estoque
- Cadastrar novo produto (nome, marca, quantidade por fardo, número de fardos, preço unitário e total calculado).
- Listar produtos cadastrados com status atual (`DISPONÍVEL` ou `ESGOTADO`).
- Alterar quantidade em estoque (entrada, saída ou ajuste manual de fardos e unidades).
- Alterar valor unitário do produto.
- Remover produto do estoque.

### Caixa
- Buscar produto para adicionar ao carrinho/venda.
- Validar estado do produto antes de incluir na compra:
  - **Não cadastrado:** bloqueia a adição.
  - **Esgotado:** bloqueia a adição e avisa que o item está sem estoque.
  - **Quantidade insuficiente:** bloqueia o produto.
  - **Disponível:** adiciona ao caixa e atualiza o estoque conforme o fluxo de venda e devolução.
- Calcular subtotal/total da compra.
