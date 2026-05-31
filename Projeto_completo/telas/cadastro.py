import customtkinter as ctk
from banco.database import cadastrar_usuario
from tkinter import messagebox


class Cadastro(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Tela de Cadastro')
        self.geometry('640x480')

        self.Preenchendo_usuario()
        self.Criando_senha()
        self.Confirmar_senha()

# Criando usuario
    def Preenchendo_usuario(self):
        self.salvar_usuario = ctk.CTkLabel(self, text='Cadastro', font=ctk.CTkFont(size=24, weight='bold'))
        self.salvar_usuario.pack(pady=50)

        self.usuario = ctk.CTkLabel(self, text='Usuario')
        self.usuario.pack()

        self.Preencher_usuario = ctk.CTkEntry(self, placeholder_text='Crie um nome de usuario', width=250)
        self.Preencher_usuario.pack()

# criando a senha
    def Criando_senha(self):
        self.senha = ctk.CTkLabel(self, text='Senha')
        self.senha.pack(pady=10)

        self.Criar_senha = ctk.CTkEntry(self, placeholder_text='Crie sua senha aqui', width=250, show='*')
        self.Criar_senha.pack()

# confirmando a senha
    def Confirmar_senha(self):
        self.confirmando = ctk.CTkLabel(self, text='Confirme sua senha')
        self.confirmando.pack(pady=10)

        self.preencher_senha = ctk.CTkEntry(self, placeholder_text='Confirme sua senha aqui',  width=250, show='*')
        self.preencher_senha.pack()

        self.botao_confirmar = ctk.CTkButton(self, text='Confirmar', width=95, fg_color='green', hover_color='darkgreen', command=self.voltar_login)
        self.botao_confirmar.pack(pady=30)
        self.messagem = ctk.CTkLabel(self, text='As senhas sao diferentes', fg_color='red')

    def voltar_login(self):
        if self.Criar_senha.get() != self.preencher_senha.get():
            self.messagem.pack()
        else:
            usuario = self.Preencher_usuario.get()
            senha = self.preencher_senha.get()

            cadastrar_usuario(usuario, senha)

            messagebox.showinfo('Successo', 'Usuario cadastrado!')

            from telas.login import Login
            self.withdraw()
            janela = Login()
            janela.mainloop()
