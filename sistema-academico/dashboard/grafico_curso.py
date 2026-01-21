import pandas as pd
import matplotlib.pyplot as plt
from database.conexao import engine

def grafico_alunos_por_curso():
    query = """
        SELECT c.nome AS curso, COUNT(a.id_aluno) AS total
        FROM curso c
        LEFT JOIN aluno a ON a.id_curso = c.id_curso
        GROUP BY c.nome
        ORDER BY c.nome
    """
    df = pd.read_sql(query, engine)

    fig, ax = plt.subplots()
    df.plot(kind="bar", x="curso", y="total", ax=ax, legend=False)
    ax.set_title("Alunos por Curso")
    ax.set_ylabel("Quantidade")

    return fig
