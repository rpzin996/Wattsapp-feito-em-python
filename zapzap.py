import os

mensagens = []

nome = input("nome: ")

while True:
  
  # limpando terminal
  os.system('cls')
  
  if len(mensagens) > 0:
     for m in mensagens:
       print (m['nome'], "_", m ['texto'])
     print("_______________")
     
       #obtendo texto
  texto = input("mensagem: ")
  if texto == "fim":
         break
       
       # adicionando mensagem na lista
  mensagens.append( {
         "nome": nome,
         "texto": texto
       })