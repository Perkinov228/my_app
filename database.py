
from sqlalchemy import create_engine, Column, Integer, String, Float, inspect
from sqlalchemy.orm import declarative_base, sessionmaker
import os, sys

Base = declarative_base()


class Record(Base):
    __tablename__ = 'records'
    id        = Column(Integer, primary_key=True)
    culture   = Column(String)
    year      = Column(Integer)
    area      = Column(Float)
    norm      = Column(Float)
    need      = Column(Float)
    basic     = Column(Float)
    sowing    = Column(Float)
    top_dress = Column(Float)


def db_path():
    base = os.path.dirname(sys.executable if getattr(sys, 'frozen', False)
                           else os.path.abspath(__file__))
    return os.path.join(base, 'harvest.db')


engine = create_engine(f'sqlite:///{db_path()}')



_insp = inspect(engine)
if _insp.has_table('records'):
    _cols = {c['name'] for c in _insp.get_columns('records')}
    if _cols != set(Record.__table__.columns.keys()):
        Record.__table__.drop(engine)
Base.metadata.create_all(engine)
session = sessionmaker(bind=engine)()


NORMS = {
    'Ячмень': 60,
    'Пшеница': 100,
    'Кукуруза': 10,
}
CULTURES = list(NORMS.keys())
N_SHARE = 0.34
SHARE_BASIC = 0.50
SHARE_SOWING = 0.25
SHARE_TOP = 0.25
PAST_YEARS = (700, 250)
