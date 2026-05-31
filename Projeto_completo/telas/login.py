import customtkinter as ctk
from telas.cadastro import Cadastro
from banco.database import verificar_login
from tkinter import messagebox

ctk.set_appearance_mode('System')

class Login(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title('Sistema de login')
        self.geometry('600x400')

        self.Preenchendo_usuario()
        self.Preenchendo_senha()
        self.Botao_logar()
        self.Botao_cadastrar()

# preenchendo usuario
    def Preenchendo_usuario(self):
        self.salvar_usuario = ctk.CTkLabel(self, text='Login', font=ctk.CTkFont(size=24, weight='bold'))
        self.salvar_usuario.pack(pady=50)

        self.usuario = ctk.CTkLabel(self, text='Usuario')
        self.usuario.pack()

        self.Preencher_usuario = ctk.CTkEntry(self, placeholder_text='Digite seu usuario aqui', width=250,)
        self.Preencher_usuario.pack()

# preenchendo a senha
    def Preenchendo_senha(self):
        self.salvar_senha = ctk.CTkLabel(self, text='senha')
        self.salvar_senha.pack()

        self.preencher_senha = ctk.CTkEntry(self, placeholder_text='Digite sua senha aqui', width=250,)
        self.preencher_senha.pack(pady=(0, 20))

# Criando botao logar
    def Botao_logar(self):
        self.Botao_ir = ctk.CTkButton(self, text='Logar', fg_color='green', hover_color='darkgreen', command=self.logar)
        self.Botao_ir.pack()

# Criando botao cadastrar
    def Botao_cadastrar(self):
        self.Botao_cadastro = ctk.CTkButton(self, text='cadastrar', fg_color='blue', hover_color='darkblue', command=self.abrir_Cadastro)
        self.Botao_cadastro.pack(pady=10)

    def abrir_Cadastro(self):
        self.withdraw()
        janela = Cadastro()
        janela.mainloop()

    def logar(self):
        usuario = self.Preencher_usuario.get()
        senha = self.preencher_senha.get()

        resultado = verificar_login(usuario, senha)

        if resultado:
            messagebox.showinfo('Sucesso', 'Login realizado')
            from telas.dashboard import Dashboard

            self.destroy()
            dashboard = Dashboard()
            dashboard.mainloop()
        else:
            messagebox.showerror('Error', 'Usuario ou senha incorretos')

janela = Login()
janela.mainloop()