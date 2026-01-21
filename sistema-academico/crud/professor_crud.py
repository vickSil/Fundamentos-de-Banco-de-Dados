from sqlalchemy.orm import sessionmaker, joinedload
from database.conexao import engine
from database.models import Professor

Session = sessionmaker(bind=engine)

def inserir_professor(siape, status, id_pessoa):
    session = Session()
    professor = Professor(
        siape=siape,
        status_matricula=status,
        id_pessoa=id_pessoa
    )
    session.add(professor)
    session.commit()
    session.close()

def atualizar_professor(id_professor, siape, status):
    session = Session()
    professor = session.query(Professor).filter_by(id_professor=id_professor).first()

    if not professor:
        session.close()
        raise ValueError("Professor não encontrado")

    professor.siape = siape
    professor.status_matricula = status
    session.commit()
    session.close()

def excluir_professor(id_professor):
    session = Session()
    professor = session.query(Professor).filter_by(id_professor=id_professor).first()
    if professor:
        session.delete(professor)
        session.commit()
    session.close()

def listar_professores():
    session = Session()
    professores = session.query(Professor).options(
        joinedload(Professor.pessoa)
    ).all()
    session.close()
    return professores
