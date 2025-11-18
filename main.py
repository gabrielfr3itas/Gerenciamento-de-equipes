#Cliente-Nicolas
import tkinter as tk
from tkinter import ttk, messagebox

class Usuario:
    def __init__(self, nome, tipo):
        self.nome = nome
        self.tipo = tipo      
        self.mensagens = []

    def enviar_mensagem(self, mensagem, equipe):
        equipe.receber_mensagem(f"{self.nome}: {mensagem}")

    def ver_mensagens(self):
        return self.mensagens


class Equipe:
    def __init__(self, nome):
        self.nome = nome
        self.membros = []
        self.historico_mensagens = []

    def adicionar_membro(self, usuario):
        if usuario not in self.membros:
            self.membros.append(usuario)
            return f"{usuario.nome} adicionado à equipe {self.nome}"
        return f"{usuario.nome} já está na equipe."

    def remover_membro(self, usuario):
        if usuario in self.membros:
            self.membros.remove(usuario)
            return f"{usuario.nome} removido da equipe {self.nome}"
        return f"{usuario.nome} não está na equipe."

    def receber_mensagem(self, mensagem):
        self.historico_mensagens.append(mensagem)
        for membro in self.membros:
            membro.mensagens.append(f"[{self.nome}] {mensagem}")


#vairaveis-globais
usuarios = {}
equipes = {}
usuario_logado = None   



#funcao-para-modificar-permissoes

def aplicar_permissoes():
    if usuario_logado.tipo == "funcionario":
        bot_criar_usuario.grid_remove()
        bot_criar_equipe.grid_remove()
        bot_add_equipe.pack_forget()
        bot_mover_usuario.pack_forget()
    else:
        bot_criar_usuario.grid()
        bot_criar_equipe.grid()
        bot_add_equipe.pack()
        bot_mover_usuario.pack()


def abrir_tela_inicial():
    inicio = tk.Toplevel()
    inicio.title("Bem-vindo")
    inicio.geometry("300x200")
    inicio.config(bg="#eaf6ff")

    ttk.Label(inicio, text="Selecione uma opção:", font=("Segoe UI", 12)).pack(pady=20)

    ttk.Button(inicio, text="Login", width=20, command=lambda: (inicio.destroy(), abrir_login())).pack(pady=10)
    ttk.Button(inicio, text="Cadastrar", width=20, command=lambda: (inicio.destroy(), abrir_cadastro())).pack(pady=10)

def abrir_cadastro():
    cadastro = tk.Toplevel()
    cadastro.title("Cadastrar Usuário")
    cadastro.geometry("350x350")
    cadastro.config(bg="#eaf6ff")

    tk.Label(cadastro, text="Nome do novo usuário:", bg="#eaf6ff").pack(pady=10)
    ent_nome = ttk.Entry(cadastro, width=25)
    ent_nome.pack()

    tk.Label(cadastro, text="Tipo do usuário:", bg="#eaf6ff").pack(pady=10)

    tipo_var = tk.StringVar(value="funcionario")
    ttk.Radiobutton(cadastro, text="Funcionário", variable=tipo_var, value="funcionario").pack()
    ttk.Radiobutton(cadastro, text="Gestor", variable=tipo_var, value="gestor").pack()

    def cadastrar():
        nome = ent_nome.get().strip()
        tipo = tipo_var.get()

        if not nome:
            messagebox.showwarning("Atenção", "Digite um nome.")
            return

        if nome in usuarios:
            messagebox.showerror("Erro", "Usuário já existe.")
            return

        usuarios[nome] = Usuario(nome, tipo)
        messagebox.showinfo("Sucesso", f"Usuário '{nome}' criado!")
        cadastro.destroy()
        abrir_tela_inicial() 

    ttk.Button(cadastro, text="Cadastrar", command=cadastrar).pack(pady=15)

    ttk.Button(cadastro, text="Voltar", command=lambda: (cadastro.destroy(), abrir_tela_inicial())).pack(pady=5)

def abrir_login():
    login = tk.Toplevel()
    login.title("Login")
    login.geometry("350x300")
    login.config(bg="#eaf6ff")

    tk.Label(login, text="Nome do usuário:", bg="#eaf6ff", font=("Segoe UI", 10)).pack(pady=10)
    ent_nome = ttk.Entry(login, width=25)
    ent_nome.pack()

    def entrar():
        global usuario_logado
        nome = ent_nome.get().strip()
        if nome in usuarios:
            usuario_logado = usuarios[nome]
            login.destroy()
            janela.deiconify()
            aplicar_permissoes()
            messagebox.showinfo("Bem-vindo", f"Você entrou como {usuario_logado.nome} ({usuario_logado.tipo})")
        else:
            messagebox.showerror("Erro", "Usuário não encontrado.")

    ttk.Button(login, text="Entrar", command=entrar).pack(pady=15)

    ttk.Button(login, text="Voltar", command=lambda: (login.destroy(), abrir_tela_inicial())).pack()

#funcoes-de-gerenciamento
def atualizar_listas():
    lista_usuarios.delete(0, tk.END)
    for nome, usuario in usuarios.items():
        equipes_do_usuario = [e.nome for e in equipes.values() if usuario in e.membros]
        equipes_txt = ", ".join(equipes_do_usuario) if equipes_do_usuario else "Nenhuma"
        lista_usuarios.insert(tk.END, f"{nome} ({usuario.tipo}) — [{equipes_txt}]")

    lista_equipes.delete(0, tk.END)
    for nome, equipe in equipes.items():
        lista_equipes.insert(tk.END, f"{nome} ({len(equipe.membros)} membros)")


def criar_usuario():
    nome = entrada_usuario.get().strip()
    tipo = tipo_usuario_var.get()

    if not nome:
        messagebox.showwarning("Atenção", "Digite um nome de usuário.")
        return
    if nome in usuarios:
        messagebox.showerror("Erro", "Usuário já existe.")
        return

    usuarios[nome] = Usuario(nome, tipo)
    entrada_usuario.delete(0, tk.END)
    atualizar_listas()
    messagebox.showinfo("Criado", f"Usuário '{nome}' criado como {tipo}.")


def criar_equipe():
    nome = entrada_equipe.get().strip()
    if not nome:
        messagebox.showwarning("Atenção", "Digite um nome de equipe.")
        return
    if nome in equipes:
        messagebox.showerror("Erro", "Equipe já existe.")
        return

    equipes[nome] = Equipe(nome)
    entrada_equipe.delete(0, tk.END)
    atualizar_listas()
    messagebox.showinfo("Criado", f"Equipe '{nome}' criada.")


def adicionar_membro_popup():
    if usuario_logado.tipo == "funcionario":
        messagebox.showerror("Permissão negada", "Somente gestores podem adicionar membros!")
        return

    try:
        idx_usuario = lista_usuarios.curselection()[0]
        item = lista_usuarios.get(idx_usuario)
        nome_usuario = item.split(" (")[0]
    except IndexError:
        messagebox.showerror("Erro", "Selecione um usuário.")
        return

    if not equipes:
        messagebox.showinfo("Aviso", "Nenhuma equipe criada ainda.")
        return

    popup = tk.Toplevel(janela)
    popup.title("Escolher Equipe")
    popup.geometry("300x280")
    popup.config(bg="#eef8ff")

    tk.Label(popup, text=f"Adicionar '{nome_usuario}' a qual equipe?", bg="#eef8ff").pack(pady=10)
    ttk.Button(popup, text="Voltar", command=popup.destroy).pack(pady=5)


    lista_popup = tk.Listbox(popup, height=6)
    for equipe_nome in equipes:
        lista_popup.insert(tk.END, equipe_nome)
    lista_popup.pack()

    def confirmar():
        try:
            nome_equipe = lista_popup.get(lista_popup.curselection()[0])
            usuario = usuarios[nome_usuario]
            equipe = equipes[nome_equipe]
            msg = equipe.adicionar_membro(usuario)
            atualizar_listas()
            messagebox.showinfo("Resultado", msg)
            popup.destroy()
        except:
            messagebox.showerror("Erro", "Selecione uma equipe.")

    ttk.Button(popup, text="Adicionar", command=confirmar).pack(pady=10)


def mover_usuario_popup():
    if usuario_logado.tipo == "funcionario":
        messagebox.showerror("Acesso negado", "Somente gestores podem mover usuários.")
        return

    try:
        idx = lista_equipes.curselection()[0]
        nome_equipe = lista_equipes.get(idx).split(" (")[0]
    except:
        messagebox.showerror("Erro", "Selecione uma equipe.")
        return

    equipe = equipes[nome_equipe]
    if not equipe.membros:
        messagebox.showinfo("Aviso", "Esta equipe não tem membros.")
        return

    popup = tk.Toplevel(janela)
    popup.title("Mover Usuário")
    popup.geometry("360x380")
    popup.config(bg="#eef8ff")

    tk.Label(popup, text="Usuário:", bg="#eef8ff").pack(pady=5)
    lista_users = tk.Listbox(popup, height=6)
    for m in equipe.membros:
        lista_users.insert(tk.END, m.nome)
    lista_users.pack(pady=5)

    tk.Label(popup, text="Mover para:", bg="#eef8ff").pack(pady=5)
    lista_eq = tk.Listbox(popup, height=6)
    for e in equipes:
        if e != nome_equipe:
            lista_eq.insert(tk.END, e)
    lista_eq.pack(pady=5)

    def mover():
        try:
            nome_user = lista_users.get(lista_users.curselection()[0])
            nova_eq = lista_eq.get(lista_eq.curselection()[0])
            equipe.remover_membro(usuarios[nome_user])
            equipes[nova_eq].adicionar_membro(usuarios[nome_user])
            atualizar_listas()
            popup.destroy()
            messagebox.showinfo("Sucesso", f"{nome_user} movido para {nova_eq}.")
        except:
            messagebox.showerror("Erro", "Selecione um usuário e uma equipe.")

    ttk.Button(popup, text="Mover", command=mover).pack(pady=10)


def ver_membros_equipe():
    try:
        idx = lista_equipes.curselection()[0]
        nome_equipe = lista_equipes.get(idx).split(" (")[0]
    except:
        messagebox.showerror("Erro", "Selecione uma equipe.")
        return

    equipe = equipes[nome_equipe]

    popup = tk.Toplevel(janela)
    popup.title("Membros")
    popup.geometry("300x300")
    popup.config(bg="#eef8ff")

    tk.Label(popup, text=f"Membros de {nome_equipe}:", bg="#eef8ff").pack(pady=10)
    lista_m = tk.Listbox(popup)
    for m in equipe.membros:
        lista_m.insert(tk.END, m.nome)
    lista_m.pack(fill="both", expand=True)



def enviar_mensagem():
    try:
        idx = lista_usuarios.curselection()[0]
        item = lista_usuarios.get(idx)
        nome = item.split(" (")[0]
    except:
        messagebox.showerror("Erro", "Selecione um usuário.")
        return

    mensagem = entrada_mensagem.get().strip()
    if not mensagem:
        messagebox.showwarning("Atenção", "Digite uma mensagem.")
        return

    usuario = usuarios[nome]
    equipes_user = [e for e in equipes.values() if usuario in e.membros]

    if not equipes_user:
        messagebox.showinfo("Aviso", f"{nome} não está em nenhuma equipe.")
        return

    popup = tk.Toplevel(janela)
    popup.title("Enviar Para")
    popup.geometry("300x260")
    popup.config(bg="#eef8ff")

    tk.Label(popup, text="Selecione a equipe:", bg="#eef8ff").pack(pady=10)

    lista_eq = tk.Listbox(popup, height=6)
    for e in equipes_user:
        lista_eq.insert(tk.END, e.nome)
    lista_eq.pack()

    def confirmar():
        try:
            eq = lista_eq.get(lista_eq.curselection()[0])
            equipes[eq].receber_mensagem(f"{usuario.nome}: {mensagem}")
            entrada_mensagem.delete(0, tk.END)
            ver_mensagens()
            popup.destroy()
        except:
            messagebox.showerror("Erro", "Selecione uma equipe.")

    ttk.Button(popup, text="Enviar", command=confirmar).pack(pady=10)


def ver_mensagens():
    try:
        idx = lista_usuarios.curselection()[0]
        item = lista_usuarios.get(idx)
        nome = item.split(" (")[0]
    except:
        messagebox.showerror("Erro", "Selecione um usuário.")
        return

    mensagens = usuarios[nome].ver_mensagens()
    caixa_mensagens.config(state="normal")
    caixa_mensagens.delete(1.0, tk.END)
    for m in mensagens:
        caixa_mensagens.insert(tk.END, m + "\n")
    caixa_mensagens.config(state="disabled")


#tela-de-gerenciamento
janela = tk.Tk()
janela.title("Gerenciador de Equipes")
janela.geometry("900x600")
janela.config(bg="#eaf6ff")
janela.withdraw() 

style = ttk.Style()
style.theme_use("clam")

ttk.Button(janela, text="Voltar", command=lambda: (janela.withdraw(), abrir_tela_inicial())).pack(pady=5)
frame_top = ttk.LabelFrame(janela, text="Gerenciar Usuários e Equipes", padding=10)
frame_top.pack(pady=15, padx=10, fill="x")


ttk.Label(frame_top, text="Novo Usuário:").grid(row=0, column=0)
entrada_usuario = ttk.Entry(frame_top, width=25)
entrada_usuario.grid(row=0, column=1, padx=5)

tipo_usuario_var = tk.StringVar(value="funcionario")
ttk.Radiobutton(frame_top, text="Funcionário", variable=tipo_usuario_var, value="funcionario").grid(row=0, column=2)
ttk.Radiobutton(frame_top, text="Gestor", variable=tipo_usuario_var, value="gestor").grid(row=0, column=3)

bot_criar_usuario = ttk.Button(frame_top, text="Criar Usuário", command=criar_usuario)
bot_criar_usuario.grid(row=0, column=4, padx=5)

ttk.Label(frame_top, text="Nova Equipe:").grid(row=1, column=0)
entrada_equipe = ttk.Entry(frame_top, width=25)
entrada_equipe.grid(row=1, column=1, padx=5)

bot_criar_equipe = ttk.Button(frame_top, text="Criar Equipe", command=criar_equipe)
bot_criar_equipe.grid(row=1, column=2, padx=5)


frame_meio = ttk.Frame(janela)
frame_meio.pack(fill="both", expand=True)

frame_usuarios = ttk.LabelFrame(frame_meio, text="Usuários")
frame_usuarios.pack(side="left", padx=10)

lista_usuarios = tk.Listbox(frame_usuarios, width=34, height=15)
lista_usuarios.pack()

frame_botoes = ttk.Frame(frame_meio)
frame_botoes.pack(side="left", padx=15)

bot_add_equipe = ttk.Button(frame_botoes, text="Adicionar à Equipe", width=20, command=adicionar_membro_popup)
bot_add_equipe.pack(pady=5)

ttk.Button(frame_botoes, text="Ver Mensagens", width=20, command=ver_mensagens).pack(pady=5)

frame_equipes = ttk.LabelFrame(frame_meio, text="Equipes")
frame_equipes.pack(side="left")

lista_equipes = tk.Listbox(frame_equipes, width=34, height=15)
lista_equipes.pack()

ttk.Button(frame_equipes, text="Ver Membros", command=ver_membros_equipe).pack(pady=5)

bot_mover_usuario = ttk.Button(frame_equipes, text="Mover Usuário", command=mover_usuario_popup)
bot_mover_usuario.pack(pady=5)

#enviar_mensagem
frame_msg = ttk.LabelFrame(janela, text="Enviar Mensagem", padding=10)
frame_msg.pack(fill="x")

entrada_mensagem = ttk.Entry(frame_msg, width=60)
entrada_mensagem.grid(row=0, column=0, padx=5)

ttk.Button(frame_msg, text="Enviar", command=enviar_mensagem).grid(row=0, column=1)

#mensagens
frame_txt = ttk.LabelFrame(janela, text="Mensagens Recebidas", padding=10)
frame_txt.pack(fill="both", expand=True)

caixa_mensagens = tk.Text(frame_txt, height=10, state="disabled")
caixa_mensagens.pack(fill="both", expand=True)

abrir_tela_inicial()


janela.mainloop()
