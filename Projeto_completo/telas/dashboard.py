import customtkinter as ctk

ctk.set_appearance_mode('Dark')
ctk.set_default_color_theme('blue')

class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title('Menu Dashboard')
        self.geometry('900x600')

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # barra lateral
        self.barra_lateral = ctk.CTkFrame(self, width=200)
        self.barra_lateral.grid(row=0, column=0, sticky='nsew')

        # parte principal
        self.janela_abas = ctk.CTkTabview(self, width=400)
        self.janela_abas.grid(row=0, column=1, sticky='nsew', padx=10)

        self.janela_abas.add('Home')
        self.janela_abas.add('Tarefas')

        self.construir_lateral()

        self.construir_home()

        self.construir_tarefas()

        self.lista_tarefas = []
        self.tarefas_concluidas = 0

    def construir_lateral(self):
        self.titulo = ctk.CTkLabel(self.barra_lateral, text='Menu', font=ctk.CTkFont(size=24, weight='bold'))
        self.titulo.pack(pady=10, padx=40)

    # botao home
        self.botao_home = ctk.CTkButton(self.barra_lateral, text='Home', fg_color='darkblue', hover_color='blue', command=self.botao_abahome)
        self.botao_home.pack(pady=30)

        self.botao_tarefa__aba = ctk.CTkButton(self.barra_lateral, text='tarefas', fg_color='darkgreen', hover_color='green', command=self.botao_abaTarefas)
        self.botao_tarefa__aba.pack(pady=30)

    # botao mudar modo
        self.switch_mododark = ctk.CTkSwitch(self.barra_lateral, text='Modo escuro', command=self.modo_dark)
        self.switch_mododark.pack(side='bottom')
        self.switch_mododark.select()

    def construir_home(self):
        self.usuario_home = self.janela_abas.tab('Home')

    # Usuario
        self.usuario = ctk.CTkLabel(self.usuario_home, text='Usuario: 1', font=ctk.CTkFont(size=24))
        self.usuario.pack(pady=35, padx=(0, 340))

    # tarefas
        self.tarefas = ctk.CTkLabel(self.usuario_home, text='Tarefas: 0', font=ctk.CTkFont(size=24))
        self.tarefas.pack(padx=(0, 340), pady=35)

    # concluidas
        self.concluidas = ctk.CTkLabel(self.usuario_home, text='Concluidas: 0', font=ctk.CTkFont(size=24))
        self.concluidas.pack(padx=(0, 340), pady=35)



    def construir_tarefas(self):
        self.Tarefas_aba = self.janela_abas.tab('Tarefas')


    # botao adicionar tarefas
        self.botao_tarefas = ctk.CTkButton(self.Tarefas_aba, text=' + ', fg_color='green', hover_color='darkgreen', command=self.tarefas_comand)
        self.botao_tarefas.pack(padx=(0, 450))

    # nome da tarefa
        self.nome_tarefa = ctk.CTkEntry(self.Tarefas_aba, placeholder_text='Nome da tarefa')
        self.nome_tarefa.pack()





    def tarefas_comand(self):
        texto = self.nome_tarefa.get()
        if texto == '':
            return
        tarefa = ctk.CTkCheckBox(self.Tarefas_aba, text=texto, command=lambda: self.concluir_tarefa(tarefa))
        tarefa.pack(pady=10)
        self.lista_tarefas.append(tarefa)
        self.atualizar_contadores()
        self.nome_tarefa.delete(0, 'end')

    def botao_abahome(self):
        self.janela_abas.set('Home')

    def botao_abaTarefas(self):
        self.janela_abas.set('Tarefas')

    def modo_dark(self):
        if self.switch_mododark.get() == 1:
            ctk.set_appearance_mode('Dark')
        else:
            ctk.set_appearance_mode('Light')

    def atualizar_contadores(self):
        self.tarefas.configure(text=f'Tarefas: {len(self.lista_tarefas)}')
        self.concluidas.configure(text=f'Concluidas: {self.tarefas_concluidas}')

    def concluir_tarefa(self, tarefa):

        tarefa.destroy()

        self.lista_tarefas.remove(tarefa)

        self.tarefas_concluidas += 1

        self.atualizar_contadores()