from sqlalchemy.orm import sessionmaker
from database.conexao import engine
from database.models import Pessoa

Session = sessionmaker(bind=engine)

def inserir_pessoa(nome, telefone, cpf, data_nasc, email, idade):
    session = Session()
    pessoa = Pessoa(
        nome_completo=nome,
        telefone=telefone,
        cpf=cpf,
        data_nasc=data_nasc,
        email=email,
        idade=idade
    )
    session.add(pessoa)
    session.commit()
    session.refresh(pessoa)
    session.close()
    return pessoa.id_pessoa


def atualizar_pessoa(id_pessoa, nome, telefone, cpf, data_nasc, email, idade):
    session = Session()
    pessoa = session.query(Pessoa).filter_by(id_pessoa=id_pessoa).first()

    if not pessoa:
        session.close()
        raise ValueError("Pessoa não encontrada")

    pessoa.nome_completo = nome
    pessoa.telefone = telefone
    pessoa.cpf = cpf
    pessoa.data_nasc = data_nasc
    pessoa.email = email
    pessoa.idade = idade

    session.commit()
    session.close()


def listar_pessoas():
    session = Session()
    pessoas = session.query(Pessoa).all()
    session.close()
    return [(p.id_pessoa, p.nome_completo) for p in pessoas]
