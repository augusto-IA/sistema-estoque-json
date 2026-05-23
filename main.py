import modals
from validation import *
stock=modals.Estoque()

while True:
    print("==//"*5,"MENU","==//"*5)
    print("1 - cadastrar produto")
    print("2 - mostrar produtos")
    print("3 - buscar produto por nome")
    print("4 - buscar produto po id")
    print("5 - vender produto")
    print("6 - atualizar quantidade")
    print("7 - atualizar preco")
    print("8 - deletar produto")
    print("9 - sair")

    match validacao_int("escolha a opcao desejada: "):
        case 1:
            id=validacao_int("id do produto: ")
            nome=validar_str("nome do produto: ")
            preco=float(input("preco do produto: "))
            qtd=validacao_int("quantidade do produto: ")
            produto=modals.Produto(id,nome,preco,qtd)
            stock.cadastrar(produto)
        case 2:
           print()
           stock.lista_produtos()

        case 3:
            nome=validar_str("qual produto quer buscar por nome: ")
            stock.buscar_nome(nome)
        
        case 4:
            id=validacao_int("qual produto quer buscar por id: ")
            print(stock.buscar_id(id))
        

        case 5:
            id=validacao_int("qual id produto quer vender: ")
            qtd=validacao_int("qual a quantidade de venda: ")
            stock.vender(id,qtd)
        case 6:
            id=validacao_int("qual o id do produto que voce quer atualizar o estoque: ")
            qtd=validacao_int("qual a quantidade para atualizar no estoque")
            stock.atualizar_qtd(id,qtd)

            

        case 7:
            id=validacao_int("qual o id do produto que voce quer atualizar o preco: ")
            preco=float(input("qual o novo preco para o produto"))
            stock.atualizar_preco(id,preco)

        case 8: 
            id=validacao_int("digite o id do produto que deseja deletar: ")
            stock.deletar(id)
            
        case 9:
            break

            

    