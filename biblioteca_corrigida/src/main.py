
import json
from datetime import datetime
import os

# ==========================
#  CLASSES
# ==========================

class Pessoa:
    def __init__(self, nome, matricula, endereco, telefone):
        self.nome = nome
        self.matricula = matricula
        self.endereco = endereco
        self.telefone = telefone

    def to_dict(self):
        return {
            "nome": self.nome,
            "matricula": self.matricula,
            "endereco": self.endereco,
            "telefone": self.telefone
        }

class Membro(Pessoa):
    pass


class Livro:
    def __init__(self, titulo, autor, isbn, ano):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.ano = ano
        self.disponivel = True

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "autor": self.autor,
            "isbn": self.isbn,
            "ano": self.ano,
            "disponivel": self.disponivel
        }


class Emprestimo:
    def __init__(self, isbn, matricula, data_emprestimo, data_devolucao=None):
        self.isbn = isbn
        self.matricula = matricula
        self.data_emprestimo = data_emprestimo
        self.data_devolucao = data_devolucao

    def to_dict(self):
        return {
            "isbn": self.isbn,
            "matricula": self.matricula,
            "data_emprestimo": self.data_emprestimo,
            "data_devolucao": self.data_devolucao
        }



# ==========================
#  SISTEMA PRINCIPAL
# ==========================

class SistemaBiblioteca:

    def __init__(self):
        self.arquivo_livros = "livros.json"
        self.arquivo_membros = "membros.json"
        self.arquivo_emprestimos = "emprestimos.json"

        self.livros = self.carregar(self.arquivo_livros)
        self.membros = self.carregar(self.arquivo_membros)
        self.emprestimos = self.carregar(self.arquivo_emprestimos)

    # ============
    # ARQUIVOS
    # ============

    def carregar(self, nome):
        if not os.path.exists(nome):
            return []
        with open(nome, "r") as f:
            return json.load(f)

    def salvar(self, nome, dados):
        with open(nome, "w") as f:
            json.dump(dados, f, indent=4)


    # ============
    #  LIVROS
    # ============

    def adicionar_livro(self):
        print("\n--- Adicionar Livro ---")
        titulo = input("Título: ")
        autor = input("Autor: ")
        isbn = input("ISBN: ")
        ano = input("Ano: ")

        livro = Livro(titulo, autor, isbn, ano)
        self.livros.append(livro.to_dict())

        self.salvar(self.arquivo_livros, self.livros)
        print("Livro adicionado!")

    def listar_livros(self):
        print("\n--- Livros Cadastrados ---")
        if not self.livros:
            print("Nenhum livro cadastrado.")
            return

        for l in self.livros:
            status = "Disponível" if l["disponivel"] else "Emprestado"
            print(f"{l['titulo']} - {l['autor']} | {l['isbn']} | {status}")

    def atualizar_livro(self):
        print("\n--- Atualizar Livro ---")
        isbn = input("Digite o ISBN do livro: ")

        for l in self.livros:
            if l["isbn"] == isbn:
                l["titulo"] = input("Novo título: ")
                l["autor"] = input("Novo autor: ")
                l["ano"] = input("Novo ano: ")
                self.salvar(self.arquivo_livros, self.livros)
                print("Livro atualizado!")
                return
        
        print("Livro não encontrado.")

    def remover_livro(self):
        print("\n--- Remover Livro ---")
        isbn = input("ISBN do livro: ")
        self.livros = [l for l in self.livros if l["isbn"] != isbn]
        self.salvar(self.arquivo_livros, self.livros)
        print("Livro removido!")


    # ============
    #  MEMBROS
    # ============

    def adicionar_membro(self):
        print("\n--- Adicionar Membro ---")
        nome = input("Nome: ")
        matricula = input("Matrícula: ")
        endereco = input("Endereço: ")
        telefone = input("Telefone: ")

        membro = Membro(nome, matricula, endereco, telefone)
        self.membros.append(membro.to_dict())

        self.salvar(self.arquivo_membros, self.membros)
        print("Membro adicionado!")

    def listar_membros(self):
        print("\n--- Membros Cadastrados ---")
        if not self.membros:
            print("Nenhum membro cadastrado.")
            return

        for m in self.membros:
            print(f"{m['nome']} | Matrícula: {m['matricula']}")

    def atualizar_membro(self):
        print("\n--- Atualizar Membro ---")
        matricula = input("Matrícula: ")

        for m in self.membros:
            if m["matricula"] == matricula:
                m["nome"] = input("Novo nome: ")
                m["endereco"] = input("Novo endereço: ")
                m["telefone"] = input("Novo telefone: ")
                self.salvar(self.arquivo_membros, self.membros)
                print("Membro atualizado!")
                return
        
        print("Membro não encontrado.")

    def remover_membro(self):
        print("\n--- Remover Membro ---")
        matricula = input("Matrícula: ")

        self.membros = [m for m in self.membros if m["matricula"] != matricula]
        self.salvar(self.arquivo_membros, self.membros)
        print("Membro removido!")


    # ============
    #  EMPRÉSTIMOS
    # ============

    def emprestar(self):
        print("\n--- Emprestar Livro ---")
        isbn = input("ISBN: ")
        matricula = input("Matrícula do membro: ")

        # verifica livro
        for l in self.livros:
            if l["isbn"] == isbn:
                if not l["disponivel"]:
                    print("Livro já está emprestado!")
                    return
                l["disponivel"] = False
                break
        else:
            print("Livro não encontrado.")
            return

        emprestimo = Emprestimo(isbn, matricula, datetime.now().strftime("%d/%m/%Y"))
        self.emprestimos.append(emprestimo.to_dict())

        self.salvar(self.arquivo_livros, self.livros)
        self.salvar(self.arquivo_emprestimos, self.emprestimos)

        print("Empréstimo registrado!")

    def listar_emprestimos(self):
        print("\n--- Empréstimos Ativos ---")
        for e in self.emprestimos:
            if e["data_devolucao"] is None:
                print(f"ISBN: {e['isbn']} | Matrícula: {e['matricula']} | Data: {e['data_emprestimo']}")

    def devolver(self):
        print("\n--- Devolver Livro ---")
        isbn = input("ISBN do livro: ")

        for e in self.emprestimos:
            if e["isbn"] == isbn and e["data_devolucao"] is None:
                e["data_devolucao"] = datetime.now().strftime("%d/%m/%Y")

                # libera o livro
                for l in self.livros:
                    if l["isbn"] == isbn:
                        l["disponivel"] = True

                self.salvar(self.arquivo_livros, self.livros)
                self.salvar(self.arquivo_emprestimos, self.emprestimos)
                print("Livro devolvido!")
                return

        print("Esse livro não está emprestado.")

    def historico(self):
        print("\n--- Histórico de Empréstimos ---")
        for e in self.emprestimos:
            print(f"ISBN {e['isbn']} | {e['matricula']} | Saída: {e['data_emprestimo']} | Devolução: {e['data_devolucao']}")


    # ==========================
    #  MENUS
    # ==========================

    def menu_livros(self):
        while True:
            print("\n--- LIVROS ---")
            print("1 - Adicionar")
            print("2 - Listar")
            print("3 - Atualizar")
            print("4 - Remover")
            print("0 - Voltar")
            op = input("Escolha: ")

            if op == "1": self.adicionar_livro()
            elif op == "2": self.listar_livros()
            elif op == "3": self.atualizar_livro()
            elif op == "4": self.remover_livro()
            elif op == "0": return
            else: print("Opção inválida.")

    def menu_membros(self):
        while True:
            print("\n--- MEMBROS ---")
            print("1 - Adicionar")
            print("2 - Listar")
            print("3 - Atualizar")
            print("4 - Remover")
            print("0 - Voltar")
            op = input("Escolha: ")

            if op == "1": self.adicionar_membro()
            elif op == "2": self.listar_membros()
            elif op == "3": self.atualizar_membro()
            elif op == "4": self.remover_membro()
            elif op == "0": return
            else: print("Opção inválida.")

    def menu_emprestimos(self):
        while True:
            print("\n--- EMPRÉSTIMOS ---")
            print("1 - Emprestar")
            print("2 - Listar empréstimos")
            print("3 - Registrar devolução")
            print("4 - Histórico")
            print("0 - Voltar")
            op = input("Escolha: ")

            if op == "1": self.emprestar()
            elif op == "2": self.listar_emprestimos()
            elif op == "3": self.devolver()
            elif op == "4": self.historico()
            elif op == "0": return
            else: print("Opção inválida.")


    # ==========================
    #  MENU PRINCIPAL
    # ==========================

    def menu(self):
        while True:
            print("\n=== SISTEMA DE BIBLIOTECA ===")
            print("1 - Livros")
            print("2 - Membros")
            print("3 - Empréstimos")
            print("0 - Sair")

            op = input("Escolha: ")

            if op == "1": self.menu_livros()
            elif op == "2": self.menu_membros()
            elif op == "3": self.menu_emprestimos()
            elif op == "0":
                print("Saindo...")
                exit()
            else:
                print("Opção inválida.")



# ==========================
#  INÍCIO DO PROGRAMA
# ==========================

if __name__ == "__main__":
    SistemaBiblioteca().menu()