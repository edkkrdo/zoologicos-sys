import tkinter as tk
from tkinter import messagebox, simpledialog
import random

# ==============================================================================
# 1. CLASSE BASE E SUBCLASSES (HERANÇA, ENCAPSULAMENTO E POLIMORFISMO)
# ==============================================================================


class Animal:
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade
        self.energia = 100
        self.tipo = "Animal Genérico"

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    def alimentar(self):
        cura = random.randint(15, 30)
        self.energia = min(100, self.energia + cura)
        return f"ALIMENTADO! Energia: +{cura}. Total: {self.energia}"

    def falar(self):
        return "Faz um som genérico."

    def correr(self):
        self.energia = max(0, self.energia - 10)
        return f"Correu um pouco. Energia restante: {self.energia}"

    def alimentacao(self):
        return "Dieta balanceada."

    def get_status(self):
        return f"Tipo: {self.tipo} | Idade: {self.__idade} | Energia: {self.energia}%"


class Onca(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.tipo = "Onça Pintada"

    def falar(self):
        return "ROOOARRR! (Rugido)"

    def correr(self):
        self.energia = max(0, self.energia - 25)
        return f"Disparou como um raio! Energia restante: {self.energia}"

    def alimentacao(self):
        return "Carnívora (Alimenta-se de carne fresca)."


class Macaco(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.tipo = "Macaco Prego"

    def falar(self):
        return "Uh-ah-ah! (Grito agudo)"

    def correr(self):
        self.energia = max(0, self.energia - 5)
        return f"Escalou uma árvore. Energia restante: {self.energia}"

    def alimentacao(self):
        return "Herbívoro/Onívoro (Frutas e insetos)."


class Papagaio(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.tipo = "Papagaio Verdadeiro"

    def falar(self):
        return "'Bom dia, Zoo!' (Imitação de fala humana)"

    def correr(self):
        self.energia = max(0, self.energia - 8)
        return f"Voou rapidamente. Energia restante: {self.energia}"

    def alimentacao(self):
        return "Granívoro (Sementes e grãos)."


class Cobra(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.tipo = "Cobra Jiboia"

    def falar(self):
        return "Ssssssss... (Sibilando)"

    def correr(self):
        self.energia = max(0, self.energia - 5)
        return f"Deslizou no chão. Energia restante: {self.energia}"

    def alimentacao(self):
        return "Carnívora (Presas pequenas inteiras)."


class Elefante(Animal):
    def __init__(self, nome, idade):
        super().__init__(nome, idade)
        self.tipo = "Elefante Africano"

    def falar(self):
        return "POOOMMM! (Bramido)"

    def correr(self):
        self.energia = max(0, self.energia - 15)
        return f"Caminhou com passos pesados. Energia restante: {self.energia}"

    def alimentacao(self):
        return "Herbívoro (Grande quantidade de vegetação)."


# ==============================================================================
# 2. SISTEMA DE ZOOLÓGICO (GERENCIAMENTO)
# ==============================================================================

class Zoologico:
    def __init__(self, nome):
        self.nome = nome
        self.animais = []

    def adicionar_animal(self, animal):
        self.animais.append(animal)

    def get_animais(self):
        return self.animais

    def alimentar_todos(self):
        mensagens = []
        for animal in self.animais:
            msg = animal.alimentar()
            mensagens.append(f"[{animal.get_nome()}]: {msg}")
        return "\n".join(mensagens)


# ==============================================================================
# 3. INTERFACE GRÁFICA (GUI)
# ==============================================================================

class ZooGUI:
    def __init__(self, master, zoo):
        self.master = master
        self.zoo = zoo
        self.master.title(f"Sistema - {zoo.nome}")
        self.master.geometry("800x600")

        self.animal_selecionado = None
        self.animal_widgets = []

        # Frames
        self.frame_top = tk.Frame(master, bd=2, relief=tk.RAISED)
        self.frame_top.pack(fill=tk.X, padx=10, pady=5)

        self.frame_lista = tk.Frame(master, bd=2, relief=tk.SUNKEN)
        self.frame_lista.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=5)

        self.frame_detalhes = tk.Frame(master, bd=2, relief=tk.GROOVE)
        self.frame_detalhes.pack(
            side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=5)

        self._criar_botoes_top()
        self._criar_detalhes()
        self.atualizar_lista_animais()

    # Botões Top
    def _criar_botoes_top(self):
        tk.Label(self.frame_top, text="Ações do Zoológico:", font=(
            "Arial", 12, "bold")).pack(side=tk.LEFT, padx=10)
        tk.Button(self.frame_top, text="Adicionar Animal",
                  command=self.mostrar_janela_adicionar).pack(side=tk.LEFT, padx=5, pady=5)
        tk.Button(self.frame_top, text="Alimentar Todos",
                  command=self.alimentar_todos_gui).pack(side=tk.LEFT, padx=5, pady=5)

    # Detalhes do animal
    def _criar_detalhes(self):
        tk.Label(self.frame_detalhes, text="Detalhes & Interação",
                 font=("Arial", 14, "bold")).pack(pady=10)
        self.lbl_nome = tk.Label(
            self.frame_detalhes, text="Nenhum animal selecionado", font=("Arial", 16))
        self.lbl_nome.pack(pady=5)
        self.lbl_status = tk.Label(
            self.frame_detalhes, text="", font=("Arial", 11), wraplength=400)
        self.lbl_status.pack(pady=5)

        tk.Label(self.frame_detalhes, text="Registro de Ações:",
                 font=("Arial", 10, "italic")).pack(pady=(15, 0))
        self.txt_output = tk.Text(
            self.frame_detalhes, height=10, width=50, state=tk.DISABLED)
        self.txt_output.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)

        self.frame_botoes_acao = tk.Frame(self.frame_detalhes)
        self.frame_botoes_acao.pack(pady=10)

        self.btn_falar = tk.Button(self.frame_botoes_acao, text="Falar (Polimorfismo)",
                                   state=tk.DISABLED, command=lambda: self.interagir_animal("falar"))
        self.btn_correr = tk.Button(self.frame_botoes_acao, text="Correr",
                                    state=tk.DISABLED, command=lambda: self.interagir_animal("correr"))
        self.btn_dieta = tk.Button(self.frame_botoes_acao, text="Dieta (Polimorfismo)",
                                   state=tk.DISABLED, command=lambda: self.interagir_animal("alimentacao"))
        self.btn_alimentar = tk.Button(self.frame_botoes_acao, text="Alimentar",
                                       state=tk.DISABLED, command=lambda: self.interagir_animal("alimentar"))

        self.btn_falar.pack(side=tk.LEFT, padx=5)
        self.btn_correr.pack(side=tk.LEFT, padx=5)
        self.btn_dieta.pack(side=tk.LEFT, padx=5)
        self.btn_alimentar.pack(side=tk.LEFT, padx=5)

    # Log
    def log_mensagem(self, titulo, mensagem):
        self.txt_output.config(state=tk.NORMAL)
        self.txt_output.insert(tk.END, f"[{titulo}]: {mensagem}\n")
        self.txt_output.see(tk.END)
        self.txt_output.config(state=tk.DISABLED)

    # Selecionar animal
    def selecionar_animal(self, animal):
        self.animal_selecionado = animal
        self.lbl_nome.config(text=f"{animal.get_nome()} ({animal.tipo})")
        self.atualizar_detalhes()
        self.btn_falar.config(state=tk.NORMAL)
        self.btn_correr.config(state=tk.NORMAL)
        self.btn_dieta.config(state=tk.NORMAL)
        self.btn_alimentar.config(state=tk.NORMAL)
        self.log_mensagem(
            "SELECIONADO", f"Você selecionou {animal.get_nome()}.")

    def atualizar_detalhes(self):
        if self.animal_selecionado:
            self.lbl_status.config(text=self.animal_selecionado.get_status())

    def atualizar_lista_animais(self):
        for widget in self.animal_widgets:
            widget.destroy()
        self.animal_widgets.clear()
        for animal in self.zoo.get_animais():
            btn_text = f"{animal.get_nome()} - {animal.tipo}"
            btn = tk.Button(self.frame_lista, text=btn_text,
                            command=lambda a=animal: self.selecionar_animal(a))
            btn.pack(fill=tk.X, padx=5, pady=2)
            self.animal_widgets.append(btn)

    # Interação com animais
    def interagir_animal(self, acao):
        if not self.animal_selecionado:
            return

        mensagem = ""
        if acao == "falar":
            mensagem = self.animal_selecionado.falar()
        elif acao == "correr":
            mensagem = self.animal_selecionado.correr()
        elif acao == "alimentacao":
            mensagem = self.animal_selecionado.alimentacao()
        elif acao == "alimentar":
            mensagem = self.animal_selecionado.alimentar()

        self.log_mensagem(acao.upper(), mensagem)
        self.atualizar_detalhes()

    def mostrar_janela_adicionar(self):
        # Janela para adicionar novo animal
        janela = tk.Toplevel(self.master)
        janela.title("Adicionar Animal")
        janela.geometry("300x400")
        janela.resizable(False, False)

        # Frames
        frame_campos = tk.Frame(janela)
        frame_campos.pack(padx=10, pady=10)

        # Campos
        tk.Label(frame_campos, text="Nome:").grid(
            row=0, column=0, sticky="e", padx=5, pady=5)
        nome_entry = tk.Entry(frame_campos)
        nome_entry.grid(row=0, column=1, sticky="w", padx=5, pady=5)

        tk.Label(frame_campos, text="Idade:").grid(
            row=1, column=0, sticky="e", padx=5, pady=5)
        idade_entry = tk.Entry(frame_campos)
        idade_entry.grid(row=1, column=1, sticky="w", padx=5, pady=5)

        # Lista de tipos
        tk.Label(frame_campos, text="Tipo:").grid(
            row=2, column=0, sticky="e", padx=5, pady=5)
        tipos = ["Onça Pintada", "Macaco Prego",
                 "Papagaio Verdadeiro", "Cobra Jiboia", "Elefante Africano"]
        tipo_var = tk.StringVar(value=tipos[0])
        tipo_menu = tk.OptionMenu(frame_campos, tipo_var, *tipos)
        tipo_menu.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

        def adicionar():
            try:
                nome = nome_entry.get().strip()
                idade = int(idade_entry.get().strip())
                tipo = tipo_var.get()

                if not nome:
                    messagebox.showerror("Erro", "Nome não pode estar vazio!")
                    return
                if idade <= 0:
                    messagebox.showerror(
                        "Erro", "Idade deve ser maior que zero!")
                    return

                novo_animal = None
                if tipo == "Onça Pintada":
                    novo_animal = Onca(nome, idade)
                elif tipo == "Macaco Prego":
                    novo_animal = Macaco(nome, idade)
                elif tipo == "Papagaio Verdadeiro":
                    novo_animal = Papagaio(nome, idade)
                elif tipo == "Cobra Jiboia":
                    novo_animal = Cobra(nome, idade)
                elif tipo == "Elefante Africano":
                    novo_animal = Elefante(nome, idade)

                self.zoo.adicionar_animal(novo_animal)
                self.atualizar_lista_animais()
                janela.destroy()
                messagebox.showinfo(
                    "Sucesso", f"{tipo} adicionado com sucesso!")

            except ValueError:
                messagebox.showerror(
                    "Erro", "Idade deve ser um número inteiro!")

        # Botão adicionar
        tk.Button(janela, text="Adicionar Animal",
                  command=adicionar).pack(pady=10)

    def alimentar_todos_gui(self):
        mensagens = self.zoo.alimentar_todos()
        self.log_mensagem("ALIMENTAR TODOS", mensagens)
        self.atualizar_detalhes()


def main():
    print("Iniciando o programa...")  # Mensagem de debug
    root = tk.Tk()
    print("Criando janela principal...")  # Mensagem de debug
    zoo = Zoologico("Zoológico Nacional")
    app = ZooGUI(root, zoo)
    print("Interface criada, iniciando mainloop...")  # Mensagem de debug
    root.mainloop()


if __name__ == "__main__":
    main()
