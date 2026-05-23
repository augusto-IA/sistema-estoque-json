import sqlite3



class Produto:
    def __init__(self,id_produto,nome,preco,quantidade,):
        self.id_produto=id_produto
        self.nome=nome
        self.preco=preco
        self.quantidade=quantidade
    
class Estoque:
    def __init__(self):
        self.conexao=sqlite3.connect("estoque.db")
        self.cursor=self.conexao.cursor()
        self.cursor.execute("""create table if not exists estoque(
                        id_produto int primary key,
                        nome varchar (50),
                        preco real,
                        quantidade smallint)""")
        self.conexao.commit() 

    def cadastrar (self,prod):
        produto_id=prod.id_produto
        produto=self.buscar_id(produto_id)
        if produto:
            print("id_produto ja cadastrado")
            

        else:
            self.cursor.execute("""insert into estoque
                            values (?,?,?,?)""",(prod.id_produto,prod.nome,prod.preco,prod.quantidade))
            self.conexao.commit()

    def lista_produtos(self):
        self.cursor.execute("""select * from estoque""")
        apresentar=self.cursor.fetchall()
        for c in apresentar:
            print( f"""id produto: {c[0]}
nome: {c[1]}
preco: {c[2]}
quantidade: {c[3]}""")
            print()



    def buscar_id(self,id_prod):           
        
        self.cursor.execute(f"""select * from estoque
                            where id_produto = ? """,(id_prod,))
        mostrar=self.cursor.fetchone()
        return mostrar     
    
    def buscar_nome(self,nome_prod):          
        self.cursor.execute("""select * from estoque
                            where nome like ?""",(f"%{nome_prod}%",))
        apresentar=self.cursor.fetchall()  
        for c in apresentar:
            print( f"""id produto: {c[0]}
nome: {c[1]}
preco: {c[2]}
quantidade: {c[3]}""")
            print()



    def atualizar_preco(self,id_prod,novo_preco):
        produto=self.buscar_id(id_prod)
        if produto:
            if novo_preco>0:
                self.cursor.execute(f"""update estoque
                                    set preco = ?
                                    where  id_produto = ? """,(novo_preco,id_prod))
                self.conexao.commit()
            else:
                print("valor invalido")
        else:
            print("produto nao cadastrado")
            
    def atualizar_qtd(self,id_prod,qtd):
        produto=self.buscar_id(id_prod)
        if produto:
            if qtd>0:
                self.cursor.execute(f"""update estoque
                                    set quantidade = quantidade+?
                                    where  id_produto = ? """,(qtd,id_prod))
                self.conexao.commit()
            else:
                print("quantidade invalido")
        else:
            print("produto nao cadastrado")

        
    def vender (self,id_prod,qtd):
        produto=self.buscar_id(id_prod)
        if produto:
            if produto[-1]>qtd:  
                self.cursor.execute(f"""update estoque
                                    set quantidade = quantidade - ?
                                    where  id_produto = ? """,(qtd,id_prod))
                self.conexao.commit()
            else:
                print("estoque insuficiente")
        else:
            print("produto nao cadastrado")
           
    

    def deletar(self,id_prod):
        produto=self.buscar_id(id_prod)
        if produto:
            self.cursor.execute("""delete from estoque
                                where id_produto = ? """,(id_prod,))
            self.conexao.commit()
    

