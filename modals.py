import json
import os



class Produto:
    def __init__(self,id_produto,nome,preco,quantidade,):
        self.id_produto=id_produto
        self.nome=nome
        self.preco=preco
        self.quantidade=quantidade
    
class Estoque:
    def __init__(self):
        self.lista=[]
        try:
            with open("estoque.json","r") as arquivo:
                dados=json.load(arquivo)
                self.lista=dados
                
        except:
            with open ("estoque.json","w") as arquivo:
                json.dump([],arquivo)

    def cadastrar (self,prod):
        produto=prod.__dict__
        id_produto=produto["id_produto"]
        buscar_prod=self.buscar(id_produto)
        if buscar_prod:
            print("produto ja cadastrado")

        else:
            self.lista.append(produto)
            with open ("estoque.json","w") as arquivo:
                json.dump(self.lista,arquivo,indent=4)
            
       

    def buscar(self,id_prod):           
    
        for item in self.lista:
            if id_prod == item["id_produto"]:
                return item

    def atualizar(self,id_prod,novo_preco):
        product=self.buscar(id_prod)
        if product in self.lista:
            product["preco"]=novo_preco
            
            with open ("estoque.json","w") as arquivo:
                json.dump(self.lista,arquivo,indent=4)
        else:
            print("produto nao cadastrado")
        
    
    def vender (self,id_prod,qtd):
        
        product=self.buscar(id_prod)
        if product in self.lista:
            if product["quantidade"]>=qtd:
                product["quantidade"]-=qtd
                with open ("estoque.json","w") as arquivo:
                    json.dump(self.lista,arquivo,indent=4)
            else:
                print("estoque insuficiente")
        else:
            print("produto nao cadastrado")

    def deletar(self,id_prod):
        nova_lista=[]
        for item in self.lista:
            if item["id_produto"]!=id_prod:
                nova_lista.append(item)
        self.lista=nova_lista
        
        with open ("estoque.json","w") as arquivo:
            json.dump(self.lista,arquivo,indent=4)


p1=Produto(5,"feijao",6.99,58)
stock=Estoque()
stock.cadastrar(p1)