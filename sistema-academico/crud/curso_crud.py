from sqlalchemy.orm import sessionmaker
from database.conexao import engine
from database.models import Curso

Session = sessionmaker(bind=engine)

def inserir_curso(nome, codigo, site, nota_mec):
    session = Session()
    curso = Curso(
        nome=nome,
        codigo=codigo,
        site=site,
        nota_mec=nota_mec
    )
    session.add(curso)
    session.commit()
    session.close()

def atualizar_curso(id_curso, nome, codigo, site, nota_mec):
    session = Session()
    curso = session.query(Curso).filter_by(id_curso=id_curso).first()

    if not curso:
        session.close()
        raise ValueError("Curso não encontrado")

    curso.nome = nome
    curso.codigo = codigo
    curso.site = site
    curso.nota_mec = nota_mec

    session.commit()
    session.close()

def excluir_curso(id_curso):
    session = Session()
    curso = session.query(Curso).filter_by(id_curso=id_curso).first()
    if curso:
        session.delete(curso)
        session.commit()
    session.close()

def listar_cursos():
    session = Session()
    cursos = session.query(Curso).all()
    session.close()
    return cursos
