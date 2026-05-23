
def validacao_int(msg):
        while True:
            try:
                valor=int(input(msg))
                if valor > 0:
                     return valor
                
                print("valor invalido")
                
            except:
                print("digite apenas numeros")


def validar_str(msg):
    while True:
        try:
            valor=str(input(msg)).strip()
            if valor.isalnum():
                    return valor
              
        except:
            print("digite apenas letras")


            
            
            
                
       

            

            
