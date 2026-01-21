import matplotlib.pyplot as plt
from sqlalchemy.orm import sessionmaker
from database.conexao import engine
from database.models import Pessoa, Aluno, Professor

Session = sessionmaker(bind=engine)

def grafico_pessoas(filtro):
    session = Session()

    total = session.query(Pessoa).count()
    alunos = session.query(Aluno).count()
    professores = session.query(Professor).count()

    if filtro == "Aluno":
        labels = ["Alunos"]
        values = [alunos]
    elif filtro == "Professor":
        labels = ["Professores"]
        values = [professores]
    elif filtro == "Aluno e Professor":
        labels = ["Alunos", "Professores"]
        values = [alunos, professores]
    elif filtro == "Sem vínculo":
        values = [total - alunos - professores]
        labels = ["Sem vínculo"]
    else:
        labels = ["Alunos", "Professores", "Sem vínculo"]
        values = [alunos, professores, total - alunos - professores]

    session.close()

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_title("Distribuição de Pessoas")

    return fig
