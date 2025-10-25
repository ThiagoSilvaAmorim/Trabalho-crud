import sqlite3

connect = sqlite3.connect("Estoque.db")
cursor = connect.cursor()

cursor.execute('''
        create table if not exists produtos (
                id integer primary key autoincrement,
                nome varchar (255),
                quantidade int,
                validade varchar(255))                    
''')
connect.commit()

while True:

      print('''
      Bem-vindo ao estoque!!!
            Menu
            1- Adicionar produto 
            2- Remover
            3- Consultar 
            4-Atualizar estoque
            0- Sair
      ''')
      opcaomenu = int(input("Escolha a opção do menu: "))

      if opcaomenu == 1 : 
            while True :
                  nome = input("Digite o nome do produto: ")
                  quantidade = int(input("Digite a quantidade do produto: "))
                  validade = input("Informe a validade do produto: ")

                  cursor.execute ("insert into produtos (nome,validade,quantidade) values(?,?,?)",(nome,validade,quantidade))
                  connect.commit()

                  pergunta = input("Deseja continuar ? [s/n]").strip()
                  if pergunta == "s":
                        continue
                  elif pergunta =="n":
                     print("voltar para o menu principal") 
                     break

      elif opcaomenu == 2 : 
            id1 = int(input("Digite o ID do produto: "))
            cursor.execute("delete from produtos where id=?",(id1,))
            connect.commit()

      elif opcaomenu == 3 : 
            cursor.execute("select * from produtos")    
            produtos = cursor.fetchall()
                  
            if len(produtos) == 0:
                  print("Não contem item cadrasto")
            else: 
                  for item in produtos:
                        print(f"ID: {item[0]}")
                        print(f"NOME: {item[1]}") 
                        print(f"QUANTIDADE: {item[2]}") 
                        print(f"VALIDADE: {item[3]}") 
                  input("Digite enter para voltar ao menu principal")
            

      elif opcaomenu == 4 :      
                 idAtualizar= int(input("Digiti o id do produto"))
                 novoNome = input("Digite o nome do produto: ")
                 novaQuantidade = int(input("Digite a quantidade do produto: "))
                 novaValidade = input("Informe a validade do produto: ")
                 cursor.execute("UPDATE produtos set nome=?,quantidade=?,validade=? where id=?",(novoNome,novaQuantidade,novaValidade,idAtualizar))
                 connect.commit()   
      
      elif opcaomenu == 0 : 
                print("Progama encerrado")
                break
              

  