from database import cadastrar_usuario
from database import verificar_login

# cadastrar usuário
cadastrar_usuario('cesar', '1234')

# verificar login
resultado = verificar_login('cesar', '1234')

if resultado:
    print('Login correto')
else:
    print('Login incorreto')