import glob
import os
import yaml
from database import Platform, Project, Tag, Session, init_db


def build_datastore():
    dir_exists = os.path.exists("awesome-selfhosted-data")
    if not dir_exists:
        os.system(
            "git clone https://github.com/awesome-selfhosted/awesome-selfhosted-data.git")
    else:
        os.system("git -C awesome-selfhosted-data pull")
    init_db()
    with Session() as session:
        # Delete old data
        session.query(Project).delete()
        session.query(Tag).delete()
        session.query(Platform).delete()

        # Get tags
        YAML_DIR = "awesome-selfhosted-data/tags"
        for filepath in glob.glob(os.path.join(YAML_DIR, "*.yml")):
            with open(filepath, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                tag = Tag(name=data.get("name"),
                          description=data.get("description"))
                session.add(tag)
        session.commit()
        # Get platforms
        YAML_DIR = "awesome-selfhosted-data/platforms"
        for filepath in glob.glob(os.path.join(YAML_DIR, "*.yml")):
            with open(filepath, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                platform = Platform(name=data.get("name"),
                                    description=data.get("description"))
                session.add(platform)
        session.commit()
        # Get projects

        YAML_DIR = "awesome-selfhosted-data/software"
        for filepath in glob.glob(os.path.join(YAML_DIR, "*.yml")):
            with open(filepath, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f)
                project = Project(
                    name=data.get("name"),
                    website_url=data.get("website_url"),
                    source_code_url=data.get("source_code_url"),
                    description=data.get("description"),
                    licenses=", ".join(data.get("licenses", [])),
                )
                for tag_name in data.get("tags", []):
                    tag = session.query(Tag).filter_by(name=tag_name).first()
                    if tag:
                        project.tags.append(tag)
                for platform_name in data.get("platforms", []):
                    platform = session.query(Platform).filter_by(
                        name=platform_name).first()
                    if platform:
                        project.platforms.append(platform)
                session.add(project)
        session.commit()
