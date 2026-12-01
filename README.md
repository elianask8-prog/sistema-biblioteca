PROJETO BIBLIOTECA


O projeto tem o objetivo de desenvolver um módulo de software em python, para uma pequena biblioteca comunitária. O sistema deve ser capaz de cadastrar livros e usuários, consultar o acervo, registrar empréstimos e devoluções e gerar relatórios, utilizando arquivos de texto (.txt) como mecanismo de persistência dos dados. Toda a lógica deve ser organizada em  funções ou procedimentos próprios, evitando código monolítico.


REQUISITOS E FUNCIONALIDADES:

O programa deve apresentar um menu interativo no console com as seguintes opções:
5.1 Cadastrar livro
Solicitar:  título, autor e ano de publicação  (codigo calculado).
Validar se o código já existe (consultando livros.txt).
Gravar o registro em livros.txt.
Função obrigatória: cadastrarLivro()


5.2 Cadastrar usuário
Solicitar: , nome e email  (id calculado).
Validar se o id já existe (consultando usuarios.txt).
Gravar o registro em usuarios.txt.
Função obrigatória: cadastroUsuario()


5.3 Listar livros
Ler livros.txt e exibir todos os registros formatados.
Se o arquivo não existir, informar "Nenhum livro cadastrado".
Função obrigatória: listarLivros()


5.4 Listar usuários
Ler usuarios.txt e exibir todos os registros formatados.
Se o arquivo não existir, informar "Nenhum usuário cadastrado".
Função obrigatória: listarUsuarios()


5.5 Buscar livro por título
Solicitar um termo de busca e exibir todos os livros cujo título contenha o termo (busca parcial, sem diferenciar maiúsculas/minúsculas).
Função obrigatória: buscarPorTitulo(termo)
5.6 Registrar empréstimo
Solicitar o código do livro e o id do usuário.
Verificar se o livro existe (em livros.txt) e se o usuário existe (em usuarios.txt).
Verificar se o livro não está emprestado (consultando emprestimos.txt).
Gravar o empréstimo em emprestimos.txt no formato codigo_livro;id_usuario;data.
A data pode ser obtida do sistema ou digitada pelo usuário (defina com sua turma).
Função obrigatória: registrarEmprestimo()
Funções auxiliares sugeridas: livroExiste(codigo), usuarioExiste(id), livroEstaEmprestado(codigo).


5.7 Registrar devolução
Solicitar o código do livro.
Localizar o empréstimo correspondente em emprestimos.txt e removê-lo do arquivo.
Se não houver empréstimo ativo para o livro, informar ao usuário.
Função obrigatória: registrarDevolucao()
Dica: como Python não permite remover uma linha diretamente de um arquivo, leia todas as linhas para uma lista, regrave o arquivo sem a linha correspondente (usando open(..., "w")) e feche-o adequadamente.


5.8 Gerar relatório
Criar o arquivo relatorio.txt contendo:
Total de livros cadastrados;
Total de usuários cadastrados;
Quantidade de livros emprestados e disponíveis;
Lista dos livros emprestados com o nome do usuário correspondente (obtido a partir de usuarios.txt, usando o id gravado em emprestimos.txt).
Exibir mensagem de confirmação ao usuário.
Função obrigatória: gerarRelatorio()
Função auxiliar sugerida: buscarNomeUsuario(id).


5.9 Sair
Encerrar o programa de forma limpa.


SOBR AS DEVOLUÇÕES: conforme o requisito do projeto, ao registrar a devolução, o empréstimo correspondente é removido do arquivo emprestimos.txt. Dessa forma, o sistema mantém apenas os empréstimos ativos.