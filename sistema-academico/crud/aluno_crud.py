from sqlalchemy.orm import sessionmaker, joinedload
from database.conexao import engine
from database.models import Aluno

Session = sessionmaker(bind=engine)

def inserir_aluno(auxilio, bolsa, data_ingresso, matricula, status, id_pessoa):
    session = Session()
    aluno = Aluno(
        auxilio=auxilio,
        bolsa=bolsa,
        data_ingresso=data_ingresso,
        matricula=matricula,
        status_matricula=status,
        id_pessoa=id_pessoa
    )
    session.add(aluno)
    session.commit()
    session.close()


def atualizar_aluno(id_aluno, auxilio, bolsa, matricula, status):
    session = Session()
    aluno = session.query(Aluno).filter_by(id_aluno=id_aluno).first()

    if not aluno:
        session.close()
        raise ValueError("Aluno não encontrado")

    aluno.auxilio = auxilio
    aluno.bolsa = bolsa
    aluno.matricula = matricula
    aluno.status_matricula = status

    session.commit()
    session.close()


def excluir_aluno(id_aluno):
    session = Session()
    aluno = session.query(Aluno).filter_by(id_aluno=id_aluno).first()
    if aluno:
        session.delete(aluno)
        session.commit()
    session.close()


def listar_alunos():
    session = Session()
    alunos = session.query(Aluno).options(joinedload(Aluno.pessoa)).all()
    session.close()
    return alunos
