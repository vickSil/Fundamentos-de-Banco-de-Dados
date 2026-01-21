from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database.conexao import Base

# ======================================================
# PESSOA
# ======================================================
class Pessoa(Base):
    __tablename__ = "pessoa"

    id_pessoa = Column(Integer, primary_key=True)
    nome_completo = Column(String, nullable=False)
    telefone = Column(String)
    cpf = Column(String, unique=True)
    data_nasc = Column(Date)
    email = Column(String)
    idade = Column(Integer)

    aluno = relationship("Aluno", back_populates="pessoa", uselist=False)
    professor = relationship("Professor", back_populates="pessoa", uselist=False)

# ======================================================
# CURSO
# ======================================================
class Curso(Base):
    __tablename__ = "curso"

    id_curso = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    codigo = Column(String, unique=True)
    site = Column(String)
    nota_mec = Column(Integer)

    alunos = relationship("Aluno", back_populates="curso")

# ======================================================
# ALUNO
# ======================================================
class Aluno(Base):
    __tablename__ = "aluno"

    id_aluno = Column(Integer, primary_key=True)
    auxilio = Column(String)
    bolsa = Column(String)
    data_ingresso = Column(Date)
    matricula = Column(Integer, unique=True)
    status_matricula = Column(String)

    id_pessoa = Column(Integer, ForeignKey("pessoa.id_pessoa"))
    id_curso = Column(Integer, ForeignKey("curso.id_curso"))

    pessoa = relationship("Pessoa", back_populates="aluno")
    curso = relationship("Curso", back_populates="alunos")

# ======================================================
# PROFESSOR
# ======================================================
class Professor(Base):
    __tablename__ = "professor"

    id_professor = Column(Integer, primary_key=True)
    siape = Column(String, unique=True)
    status_matricula = Column(String)

    id_pessoa = Column(Integer, ForeignKey("pessoa.id_pessoa"))

    pessoa = relationship("Pessoa", back_populates="professor")
