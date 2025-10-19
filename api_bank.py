import os
from sqlalchemy import create_engine, Column, Integer, String, inspect
from sqlalchemy.orm import declarative_base, sessionmaker

class models_table(object):
    def __init__(self):
        data_folder = os.path.join(os.getcwd(), "sys_data")
        os.makedirs(data_folder, exist_ok=True)
        db_path = os.path.join(data_folder, "api.sqlite")
        engine = create_engine(f"sqlite:///{db_path}", echo=False)

        self.engine = engine
        self.table_obj = None

        Base = declarative_base()

        class User(Base):
            __tablename__ = 'models'
            id = Column(Integer, primary_key=True, autoincrement=True)
            model = Column(String(50), unique=True)
            api_key = Column(String(300), unique=True)

        inspector = inspect(self.engine)
        if 'models' not in inspector.get_table_names():
            Base.metadata.create_all(self.engine)

        self.table_obj = User

    def append_data(self, model, api_key):
        Session = sessionmaker(bind=self.engine)
        session = Session()
        table_data = self.table_obj(model=model, api_key=api_key)
        session.add(table_data)
        session.commit()
        session.close()

    def retrive_api(self, model):
        Session = sessionmaker(bind=self.engine)
        session = Session()
        result = session.query(self.table_obj).filter(self.table_obj.model == model).first()
        session.close()
        return result.api_key if result else None 

    def update_api(self, model_name, new_api):
        Session = sessionmaker(bind=self.engine)
        session = Session()
        user = session.query(self.table_obj).filter(self.table_obj.model == model_name).first()
        if user:
            user.api_key = new_api
            session.commit()
        session.close()

    def delete_api(self, model_name):
        Session = sessionmaker(bind=self.engine)
        session = Session()
        user = session.query(self.table_obj).filter(self.table_obj.model == model_name).first()
        if user:
            session.delete(user)
            session.commit()
        session.close()