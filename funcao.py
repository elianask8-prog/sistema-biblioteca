# CADASTRAR LIVROS
def cadastrarLivro():  # cadastra os livros

    codigo = proximoCodigo()  # LIGA AUTOMATICAMENTE AS DUAS FUNÇOES
    titulo = input("Informe o titulo:")
    autor = input("Informe o autor:")
    ano = input("Informe o anos:")

    with open("livros.txt", "a", encoding="utf-8") as arquivo:  #abre o arquivo e  guarda a inf. 
        arquivo.write(f"{codigo};{titulo};{autor};{ano}\n")  #escreve e salva as inf. no arquivo

    print("livro cadrastado!")




def proximoCodigo(): # PARA ARMAZENAR O CODIGO NO PROXIMO DEPOIS DO ULTIMO

    livros = lerLivros()  # chama a funçao lerLivros , e livros recebe uma lista com os livros
    codigo = []  #lista vazia

    for livro in livros: #percorre
        colunas = livro.strip().split(";")   # quebra e limpa
        codigo.append(int(colunas[0]))  #pega o codigo ,traforma em numero int e adc na lista


    if len(codigo) == 0:  # conta o q tem na lista/ verifica se tem alguma coisa/ retorna o n 1
        return 1
        
    ultimo = max(codigo)
                                #encontra o maior e retorna +1
    return ultimo + 1


# CADASTRO DO USUARIO


def cadastrarUsuario():

    codigo = proximoCodigoUsuario()  # LIGA AUTOMATICAMENTE AS DUAS FUNÇOES
    nome = input("Informe o nome:")
    email = input("Informe o email:")

    with open("usuarios.txt", "a", encoding="utf-8") as arquivo:  #abre o arquivo e  guarda a inf.
        arquivo.write(f"{codigo};{nome};{email}\n")   #escreve e salva as inf. no arquivo


# PROXIMO CADASTRO DEPOIS DO ULTIMO
def proximoCodigoUsuario():
    usuarios = lerUsuarios() # chama a funçao lerUsuarios , e usuario recebe uma lista com os usuarios
    codigo = [] #lista vazia

    for usuario in usuarios: #percorre
        coluna = usuario.strip().split(";")  #quebra e limpa
        codigo.append(int(coluna[0]))  #pega o codigo e tranforma em n e adc a lista

    if len(codigo) == 0:  #faz com que o primeiro usuário receba o ID 1. / para o programa não quebrar
        return 1   #se o codigo não existir  retornar 1
    
    ultimo = max(codigo)  #pega o maior codigo e retorna +1 pra virar o proximo
    return ultimo + 1


# LISTAR LIVROS


def listarLivros():

    livros = lerLivros()  #livros chama a funcao ler livro

    if len(livros) == 0:  #codiçao se o codigo igual a 0 nao existir
        print("Nenhum livro cadastrado")  #aparecer pro usuario o print
        return

    for livro in livros:
        coluna = livro.strip().split(";") #quebra e limpa
        print(f"Codigo:{coluna[0]} , Título: {coluna[1]}, Autor: {coluna[2]}, Ano: {coluna[3]} ")   #formata e deixa organizado quem pertence a quem


# LISTAR USUARIO


def listarUsuarios():
    usuarios = lerUsuarios()

    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado")
        return

    for usuario in usuarios:
        coluna= usuario.strip().split(";")
        print(f"Id: {coluna[0]}, Nome: {coluna[1]}, Email: {coluna[2]} ")  #formata e deixa organizado quem pertence a quem


# MOSTRAR OS LIVROS
def lerLivros():     #  funcao ler livro é o lugar onde o programa abre um arquivo pra ler os dados
    try:  #FAZ O PROGRAMA NÃO QUEBRAR
        with open("livros.txt", "r", encoding="utf-8") as arquivo:
            dados = arquivo.readlines()
            return dados
    except FileNotFoundError:  #  O EXCEPT só roda quando não a dados existentes.   
        return[]   #  SE O ARQUIVO NÃO EXISTE ELE DEVOLVE A LISTA VAZIA ASSIM O PROGRAMA NÃO QURA


# MOSTRAR OS USUARIOS
def lerUsuarios():    #  é o lugar onde o programa abre um arquivo pra ler os dados
    try:                             
        with open("usuarios.txt", "r", encoding="utf-8") as arquivo:
            dados = arquivo.readlines()
            return dados
    except FileNotFoundError:   # O EXCEPT só roda quando não a dados existentes.
        return[] #se o arquivo nãoexiste devolve a lista vazia


# BUSCAR OS LIVROS MESMO SE O USUARIO ESCREVER DE LETRA MAIUSCULA
def buscarPorTitulo(termo: str):
    livros = lerLivros()
    for livro in livros:
        coluna= livro.strip().split(';')
        if termo.lower() in livro.lower():  # para o programa não qubrar transforma ltra maiuscula em minuscula
            print(livro)


# REGISTRAR EMPRÉSTIMOS

# BUSCA OS LIVROS PELO ID= numero


def buscaLivrosPorId(id: int):
    livros = lerLivros()
    for livro in livros:
        coluna = livro.strip().split(";")
        if id == int(coluna[0]):
            return livro


# print(buscaLivrosPorId(3))


# BUSCA USUARIO, SABER SE ELE EXISTE, BUSCA POR ID


def buscaUsuarioPorId(id: int):
    usuarios = lerUsuarios()
    for usuario in usuarios:
        coluna = usuario.strip().split(";")
        if id == int(coluna[0]):
            return usuario


# print(buscaUsuarioPorId(2))


# VERIFICAR SE O LIVRO NÃO ESTÁ EMPRESTADO


def verificarEmprestimos():    #  é o lugar onde o programa abre um arquivo pra ler os dados
    try:  
        with open("emprestimos.txt", "r", encoding="utf-8") as arquivo:
            dados = arquivo.readlines()
            return dados
    except FileNotFoundError: #se o arquivo não existir devolve a lista vazia / O EXCEPT só roda quando não a dados existentes.
        return[]


def consultaEmprestimos(id: int):
    emprestimos = verificarEmprestimos()
    for emprestimo in emprestimos:
        coluna = emprestimo.strip().split(";")
        if (int(coluna[0]) == id) and coluna[
            4
        ] == "ativo":  # coluna[0] codigo do livro,  id percorre pra ver se se há algum emprestado  # status

            print("Livro emprestado")
            return True
    return False


# GRAVAR EMPRESTIMOS


def registrarEmprestimo():
    import datetime   #modulo de datas

    data = str(datetime.date.today())   # regista a data do emprestimo não precisando pedir para o usuario

    try:  #inicia a execução 
        codigo_livro = int(input("Informe o código do livro:"))
        id_usuario = int(input("Informe o código do usuario:"))
    except ValueError: #se houver um erro   
        print("Digite somente numeros")
        return   #encerra a função pra não continuar  o emprestimo
    
    data_devolucao = ""
    status = "ativo"

    if not livroExiste(codigo_livro):
        print("Livro não encontado.")
        return

    if not usuarioExiste(id_usuario):
        print("Usuario não encontrado")
        return

    if livroEstaEmprestado(codigo_livro):
        print("Esse livro encontrasse emprestado")
        return

    with open("emprestimos.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{codigo_livro};{id_usuario};{data};{data_devolucao};{status}\n")
        print("Emprestimo registrado com sucesso")


# registrarEmprestimo()

# FUNCAO AUXILIAR SUGERIDA, PARA VER SE EXISTE O LIVRO

#SE JÁ STÁ CADASTRADO NO SISTEMA


def livroExiste(codigo):
    livros = buscaLivrosPorId(codigo)  #código recebidocomo parametro 

    if livros:  
        return True  #se encontrou o livro

    return False #se não encontrou não entra na condicão


# FUNCAO AUXILIAR SUGERIDA, PARA VER SE EXISTE O USUARIO


def usuarioExiste(id):
    usuario = buscaUsuarioPorId(id)

    if usuario:
        return True
    return False


# FUNCAO AUXILIAR SUGERIDA, PARA VER SE O LIVRO ESTÁ DISPONIVEL


def livroEstaEmprestado(codigo):
    emprestimo = consultaEmprestimos(codigo)

    if emprestimo:
        return True
    return False


# REGISTRAR DEVOLUÇÃO



def registrarDevolucao():
   

    try: #pro sistema não quebrar

        codigo = int(input("Informe o código do livro:"))  # solicita o codigo

    except ValueError: #caso seje registrado um str , 
        print("Digite somente numero") #aparcera essa messagem
        return #o programa sera encerrado , para não registrar a devolução

    livros = verificarEmprestimos()
    resto = []  # guarda todo os emprestimos q deve ficar
    encontrou = False  # informa se foi encontado ou não

    for livro in livros:  # percorre
        coluna = livro.strip().split(";")  # quebra e tira os espaços

        if int(coluna[0]) == codigo and coluna[4]== "ativo":  # condição 

            encontrou = True
        else:
            resto.append(livro)

    if encontrou:

        with open("emprestimos.txt", "w", encoding="utf-8") as arquivo:
            for livro in resto:
                arquivo.write(livro)

        print("Devolução efetuada com sucesso")
    else:
        print("Código não existente")


# registrarDevolucao()

# GERAR RELATORIO


def relatorioLivros():

    livrosCadastrado = lerLivros()

    cont = 0

    for livroCadastrado in livrosCadastrado:

        cont += 1

    # print("A quantidade livros cadastrasdos é : ", cont)
    return cont


# relatorioLivros()


def relatorioUsuarios():

    usuariosCadastrado = lerUsuarios()

    cont = 0

    for usuarioCadastrado in usuariosCadastrado:

        cont += 1
    # print("A quantidade usuarios cadastrasdos é : ", cont)
    return cont


# relatorioUsuarios()

#RELTÓRIO EMPRESTIMO

def relatorioEmprestimo():

    livrosEmprestado = verificarEmprestimos()
    

    # Quantidade de livros emprestados

    cont1 = 0  # contador quantidade total

    cont = 0  # quantidade disponivel

    for livroEmprestado in livrosEmprestado:  # percorre

        coluna = livroEmprestado.strip().split(";")  # quebra e tira os espaços
        if coluna[4] == "ativo":  # livros ativos  # acha o livros ativos e conta
            cont += 1

        cont1 += 1

    return cont, cont1


def listaLivrosEmprestados():# LISTA DE LIVROS  EMPRESTADOS

    emprestimos = verificarEmprestimos()
    L = []

    for emprestimo in emprestimos:
        coluna = emprestimo.strip().split(";")

        if coluna[4] == "ativo":
            L.append(emprestimo)
    return L






#precisa ARRUMA O RESTANTE E JUNTA TODOS EM UM RELATORIO FINAL

def gerarRelatorio():
    livros=relatorioLivros()
    usuarios=relatorioUsuarios()
    emprestimos,_=relatorioEmprestimo()
    listaLivros=listaLivrosEmprestados()
    
    disponiveis = livros - emprestimos

    with open("relatorio.txt", "w", encoding="utf-8") as arquivo:  #abrindo o arquivo pra escrita apagando o q tinha antes

        arquivo.write("RELATORIO DA BIBLIOTECA\n\n") #escreve o titulo , \n pula linha

       
        arquivo.write(f"Total de livros: {livros}\n\n\n") #grava o a informacao no arquivo e pula linha
        arquivo.write(f"Total de usuarios: {usuarios}\n\n\n")
        arquivo.write(f"Livros emprestados: {emprestimos}\n\n\n")
        arquivo.write(f"Livros disponiveis: {disponiveis}\n\n\n")

        arquivo.write("LIVROS EMPRESTADOS:\n\n\n") #outro titulo

        for livro in listaLivros:  #percorre 

            coluna = livro.strip().split(";") #qubra e tira espaços


            idLivro = int(coluna[0])    
            idUsuario = int(coluna[1])  #informa quais são os id
            

            dadosLivro = buscaLivrosPorId(idLivro)   #chamando a função existente
            dadosUsuario = buscaUsuarioPorId(idUsuario)

            if dadosLivro and dadosUsuario:  #verficando 

                livroSeparado = dadosLivro.strip().split(";")
                usuarioSeparado = dadosUsuario.strip().split(";")

                arquivo.write(f"Livro: {livroSeparado[1]}\n")
                arquivo.write(f"Usuario: {usuarioSeparado[1]}\n\n")

    print("Relatorio gerado com sucesso")


#gerarRelatorio()

def relarioFinal():
    gerarRelatorio()  #gera o relatório atualizado antes de mostrar
    with open("relatorio.txt", 'r', encoding='utf-8') as arquivo: #abre o arquivo
        print(arquivo.read()) #le todo o conteudo do arquivo , e mostrao

#relarioFinal()


def buscaTitulo():
    titulo=(input("Informe o titulo: "))
    buscarPorTitulo(titulo)



# MENU PRINCIPAL


def menuPrincipal():
    import os

    menu = {  # lista de funçoes
        "1": cadastrarLivro,
        "2": listarLivros,
        "3": cadastrarUsuario,
        "4": listarUsuarios,
        "5": registrarEmprestimo,
        "6": registrarDevolucao,
        "7": relarioFinal,
        "8": buscaTitulo
    }
    os.system("cls")  # limpa a tela anterior

    while True:
        print("SISTEMA DE BIBLIOTECA")  # opçoes pro usuario acessar
        print("1 - Cadastrar livro")
        print("2 - Listar livros")
        print("3 - Cadastrar usuário")
        print("4 - Listar usuários")
        print("5 - Registrar empréstimo")
        print("6 - Devolver livro")
        print("7 - Relatório ")
        print("8 - Busca livro por titulo")
        print("0 - Sair")

        escolha = input("Escolha uma opção: ")  # escolha do usuario

        if escolha == "0":  # se a opçao não existir parar o programa
            break

        if escolha in menu: 
            
            if escolha == "5":  # pra aparecer a lista quando o usuario for registrar o emprestimo 
                listarLivros()

            menu[escolha]()   # chama a funçao conforme a escolha do usuario o ()
            input() #retorna uma string
        




menuPrincipal()
