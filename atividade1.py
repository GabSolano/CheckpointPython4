#1. (2.0) Uma mensagem ´e composta pelos seguintes dados:
#• assunto
#• destinatario
#• remetente
#• conteudo
#(a) Crie uma fun¸c˜ao que recebe cada um dos valores que comp˜oe a mensagem,
#transforme em um dicion´ario e armazene em uma lista.
#(b) Crie 20 mensagens usando a fun¸c˜ao do item anterior


mensagens = []

def criar_mensagens(assunto, destinatario, remetente, conteudo):
    mensagem = {
        "assunto": assunto,
        "destinatario": destinatario,
        "remetente": remetente,
        "conteudo":conteudo
    }
    mensagens.append(mensagem)
    
for i in range(1, 21):
    assunto = f"assunto{i}"
    destinatario = f"aluno{i}@fiap.com"
    remetente = f"prof{i}@fiap.com"
    conteudo = f"lorem ipsum {i}"
    criar_mensagens(assunto, destinatario, remetente, conteudo)
    
  
 #   Crie uma função que ordena a lista de mensagens do exercício 1 por ordem de destinatário.
  
    
def ordenar_usando_destinatario(mensagens):
    n = len(mensagens)
    i = 0
    while i < n - 1:
        pos_menor = i
        k = i + 1
        while k < n:
            if mensagens[k]["destinatario"] < mensagens[pos_menor]["destinatario"]:
                pos_menor = k
            k = k + 1
        if pos_menor != i:
            pos_i = mensagens[i]
            mensagens[i] = mensagens[pos_menor]
            mensagens[pos_menor] = pos_i
        i = i + 1
"""
k = 0
while k < len(mensagens):
    msg = mensagens[k]
    print("Mensagem", k + 1)
    print("  Assunto:", msg["assunto"])
    print("  Destinatário:", msg["destinatario"])
    print("  Remetente:", msg["remetente"])
    print("  Conteúdo:", msg["conteudo"])
    print("-" * 30)
    k = k + 1
"""

# Implemente uma função em Python que executa a busca binária sobre a lista do exercício 2
# e que retorna todas as mensagens (dicionários) de um destinatário.
    
def busca_binaria(mensagens, destinatario_escolhido):
    inicio = 0
    fim = len(mensagens) - 1 
    posicao = -1
    
    while inicio <= fim:
        meio = (inicio + fim) // 2
        dest = mensagens[meio]["destinatario"]

        if dest == destinatario_escolhido:
            posicao = meio
            break
        elif dest < destinatario_escolhido:
            inicio = meio + 1
        else:
            fim = meio - 1

    if posicao == -1:
        return []

    i = posicao
    while i - 1 >= 0 and mensagens[i - 1]["destinatario"] == destinatario_escolhido:
        i = i - 1

    resultado = []
    j = i
    while j < len(mensagens) and mensagens[j]["destinatario"] == destinatario_escolhido:
        resultado.append(mensagens[j])
        j = j + 1

    return resultado

#Monte um menu que permita:

#Cadastrar uma nova mensagem.
#Fazer buscas no conjunto de 
# mensagens pelo destinatário.

def main():
    while True:
        print("\n ------- MENU ------- ")
        print("1 - Cadastrar nova mensagem")
        print("2 - Buscar mensagens por destinatário")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            assunto = input("Assunto: ")
            destinatario = input("Destinatário (email): ")
            remetente = input("Remetente (email): ")
            conteudo = input("Conteúdo: ")

            criar_mensagens(assunto, destinatario, remetente, conteudo)
            ordenar_usando_destinatario(mensagens)
            print("Mensagem cadastrada com sucesso!")

        elif opcao == "2":
            dest = input("Digite o destinatário (email) para buscar: ")
            resultados = busca_binaria(mensagens, dest)

            if len(resultados) == 0:
                print("Nenhuma mensagem encontrada para esse destinatário.")
            else:
                print("Mensagens encontradas:")
                i = 0
                while i < len(resultados):
                    msg = resultados[i]
                    print("-" * 30)
                    print("Assunto:", msg["assunto"])
                    print("Destinatário:", msg["destinatario"])
                    print("Remetente:", msg["remetente"])
                    print("Conteúdo:", msg["conteudo"])
                    i = i + 1
                print("-" * 30)

        elif opcao == "0":
            print("Menu encerrado.")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    ordenar_usando_destinatario(mensagens)
    main()
