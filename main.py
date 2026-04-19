import sqlite3

conexao = sqlite3.connect('biblioteca_oficial.db')
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Biblioteca (
    id_livro INT PRIMARY KEY,
    titulo VARCHAR(100),
    id_aluno INT
    )
""")

conexao.commit()
print("Fundação Pronta !")

while True:
    print("\n--- MENU DA BIBLIOTECA ---")
    print("0. Listar todos os Livros Cadastrados")
    print("1. Cadastrar Livro")
    print("2. Pesquisar Livro")
    print("3. Devolver Livro")
    print("4. Apagar Livro")
    print("5. Sair do Sistema")

    # Pegamos a escolha do usuário (como texto mesmo)
    opcao = input("Escolha uma opção: ")

    if opcao == '0':
        print("\n[ LISTANDO TODOS OS LIVROS ]")
        cursor.execute("SELECT id_livro, titulo, id_aluno FROM Biblioteca")
        resultado = cursor.fetchall()

        for pacote in resultado:
            print(f"ID: {pacote[0]} | Título: {pacote[1]} | Aluno: {pacote[2]}")

    elif opcao == '1':
        print("\n[ CADASTRANDO NOVO LIVRO ]")
        id_livro = int(input("Digite o ID do livro: "))
        titulo = input("Digite o título do livro: ")
        id_aluno = int(input("Digite o ID do aluno: "))
        cursor.execute("INSERT INTO Biblioteca (id_livro, titulo, id_aluno) VALUES (?, ?, ?)", (id_livro, titulo, id_aluno))
        conexao.commit()
        print("Livro cadastrado com sucesso!")

    elif opcao == '2':
        print("\n[ PESQUISAR LIVRO ]")
        try:
            id_pesquisa = int(input("Digite o ID do livro que você está buscando: "))
            cursor.execute("SELECT titulo, id_aluno FROM Biblioteca WHERE id_livro = ?", [id_pesquisa])
            resultado = cursor.fetchone()

            if resultado != None:
                print(f"\n✅ O livro {resultado[0]} está com o aluno {resultado[1]}")
            else:
                print(f"\n❌ Livro com o ID: {id_pesquisa} não encontrado !")

        except ValueError:
              print("\n❌ ERRO DE DIGITAÇÃO - Por favor, digite APENAS NÚMEROS para pesquisar o ID!")

    elif opcao == '3':
        print("\n[ DEVOLVER LIVRO ]")
        id_devolucao = int(input("Digite o ID do livro que está sendo devolvido: "))

        cursor.execute("SELECT titulo FROM Biblioteca WHERE id_livro = ?", [id_devolucao])
        resultado = cursor.fetchone()

        # CORREÇÃO AQUI: Este bloco 'if/else' inteiro foi empurrado para a direita
        if resultado != None:
            titulo_do_livro = resultado[0]
            cursor.execute("UPDATE Biblioteca SET id_aluno = NULL WHERE id_livro = ?", [id_devolucao])
            conexao.commit()
            print(f"\n✅ O livro '{titulo_do_livro}' foi devolvido com sucesso !")
        else:
            print(f"\n❌ Livro com o ID: {id_devolucao} não encontrado !")

    elif opcao == '4':
        print("\n[ APAGAR LIVRO ]")
        id_apagar = int(input("Digite o ID do livro que você quer apagar: "))

        cursor.execute("SELECT titulo FROM Biblioteca WHERE id_livro = ?", [id_apagar])
        resultado = cursor.fetchone()

        # CORREÇÃO AQUI: Este bloco 'if/else' inteiro também foi empurrado para a direita
        if resultado != None:
            titulo_do_livro = resultado[0]
            cursor.execute("DELETE FROM Biblioteca WHERE id_livro = ?", [id_apagar])
            conexao.commit()
            print(f"\n✅ O livro '{titulo_do_livro}' foi apagado com sucesso !")
        else:
            print(f"\n❌ Livro com o ID: {id_apagar} não encontrado !")

    elif opcao == '5':
        print("\nFechando a biblioteca. Até logo!")
        conexao.close() # Fechamos a porta do cofre
        break           # Quebramos o laço infinito e o programa acaba!

    else:
        # Se o usuário digitar 'A' ou '9', o sistema não quebra!
        print("\n❌ Opção inválida! Tente novamente.")