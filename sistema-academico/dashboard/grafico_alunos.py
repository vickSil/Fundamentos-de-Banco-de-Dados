import pandas as pd
import matplotlib.pyplot as plt
from database.conexao import engine

def grafico_alunos_por_status():
    query = """
    SELECT status_matricula, COUNT(*) AS total
    FROM aluno
    GROUP BY status_matricula
    """
    df = pd.read_sql(query, engine)

    fig, ax = plt.subplots(figsize=(6, 4))
    df.plot(kind="bar", x="status_matricula", y="total", ax=ax, legend=False)

    ax.set_title("Alunos por Status")
    ax.set_xlabel("Status")
    ax.set_ylabel("Quantidade")
    plt.tight_layout()

    return fig
