from sqlalchemy import Column, Integer, String, Text, create_engine, Table, ForeignKey
from sqlalchemy.orm import relationship, sessionmaker, declarative_base


DATABASE_URL = "sqlite:///./projects.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

project_tag = Table(
    "project_tag", Base.metadata,
    Column("project_id", Integer, ForeignKey("projects.id")),
    Column("tag_id", Integer, ForeignKey("tags.id"))
)

project_platform = Table(
    "project_platform", Base.metadata,
    Column("project_id", Integer, ForeignKey("projects.id")),
    Column("platform_id", Integer, ForeignKey("platforms.id"))
)


class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    website_url = Column(String)
    source_code_url = Column(String)
    description = Column(Text)
    licenses = Column(Text)
    platforms = relationship("Platform", secondary=project_platform,
                             back_populates="projects")
    tags = relationship("Tag", secondary=project_tag,
                        back_populates="projects")


class Tag(Base):
    __tablename__ = "tags"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    projects = relationship(
        "Project", secondary=project_tag, back_populates="tags")


class Platform(Base):
    __tablename__ = "platforms"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(Text)
    projects = relationship(
        "Project", secondary=project_platform, back_populates="platforms")


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()


if __name__ == "__main__":
    init_db()
