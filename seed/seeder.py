import argparse
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemyseeder import ResolvingSeeder

from app.core.settings import settings

parser = argparse.ArgumentParser()
parser.add_argument("revision")
args = parser.parse_args()

DATABASE_URL = settings.DATABASE_URL

engine = create_engine(DATABASE_URL)
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

with Session() as session:
    seeder = ResolvingSeeder(session)
    json_path = os.path.join(
        os.path.dirname(__file__),
        "versions",
        f"{args.revision}.json",
    )
    seeder.load_entities_from_json_file(json_path)
    session.commit()
