from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, Text

db = SQLAlchemy()


class Profile(db.Model):  # type: ignore
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    title = Column(String(100))
    about = Column(Text)
    avatar_url = Column(String(255))

    def __init__(self, name=None, title=None, about=None, avatar_url=None):
        self.name = name
        self.title = title
        self.about = about
        self.avatar_url = avatar_url


class Skill(db.Model):  # type: ignore
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    percentage = Column(Integer)

    def __init__(self, name=None, percentage=None):
        self.name = name
        self.percentage = percentage


class Experience(db.Model):  # type: ignore
    id = Column(Integer, primary_key=True)
    company = Column(String(100))
    role = Column(String(100))
    duration = Column(String(50))
    description = Column(Text)

    def __init__(self, company=None, role=None, duration=None, description=None):
        self.company = company
        self.role = role
        self.duration = duration
        self.description = description


class Project(db.Model):  # type: ignore
    id = Column(Integer, primary_key=True)
    title = Column(String(100))
    description = Column(Text)
    image_url = Column(String(255))
    project_url = Column(String(255))

    def __init__(self, title=None, description=None, image_url=None, project_url=None):
        self.title = title
        self.description = description
        self.image_url = image_url
        self.project_url = project_url


def get_profile():
    p = Profile.query.first()
    if p:
        return {
            "name": p.name,
            "title": p.title,
            "about": p.about,
            "avatar_url": p.avatar_url}
    return {}


def update_profile(data):
    p = Profile.query.first()
    if not p:
        p = Profile()  # type: ignore
        db.session.add(p)
    if 'name' in data:
        p.name = data['name']
    if 'title' in data:
        p.title = data['title']
    if 'about' in data:
        p.about = data['about']
    if 'avatar_url' in data:
        p.avatar_url = data['avatar_url']
    db.session.commit()


def get_skills():
    return [{"id": s.id, "name": s.name, "percentage": s.percentage}
            for s in Skill.query.all()]


def add_skill(name, pct):
    s = Skill(name=name, percentage=int(pct))  # type: ignore
    db.session.add(s)
    db.session.commit()


def delete_skill(sid):
    s = Skill.query.get(sid)
    if s:
        db.session.delete(s)
        db.session.commit()


def get_experiences():
    return [{"id": e.id,
             "company": e.company,
             "role": e.role,
             "duration": e.duration,
             "description": e.description} for e in Experience.query.all()]


def add_experience(comp, role, dur, desc):
    e = Experience(company=comp, role=role, duration=dur, description=desc)  # type: ignore
    db.session.add(e)
    db.session.commit()


def delete_experience(eid):
    e = Experience.query.get(eid)
    if e:
        db.session.delete(e)
        db.session.commit()


def get_projects():
    return [{"id": p.id,
             "title": p.title,
             "description": p.description,
             "image_url": p.image_url,
             "project_url": p.project_url} for p in Project.query.all()]


def add_project(title, desc, img_url, proj_url):
    p = Project(  # type: ignore
        title=title,
        description=desc,
        image_url=img_url,
        project_url=proj_url)
    db.session.add(p)
    db.session.commit()


def delete_project(pid):
    p = Project.query.get(pid)
    if p:
        db.session.delete(p)
        db.session.commit()
