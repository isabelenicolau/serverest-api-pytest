from faker import Faker

fake = Faker('pt_BR')

def gerar_usuario(administrador='true'):
    return{
        'nome': fake.name(),
        'email': fake.unique.email(),
        'password': fake.password(length=10),
        'administrador': administrador
    }