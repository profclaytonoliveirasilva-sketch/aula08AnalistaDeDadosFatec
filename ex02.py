def buscarAlunos():
    alunos = {"Ana":8.5,"Bruno":7.0,"Carlos":9.2}
    try:
        nome = input("Digite o nome do aluno: ").capitalize()
        nota = alunos[nome]
    except KeyError:
        print("Erro: Aluno não encontrado!")
    else:
        print(f"Nota de {nome}: {nota}")
    finally:
        print("Busca de aluno concluída.")
buscarAlunos()