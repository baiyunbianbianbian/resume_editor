from dataclasses import dataclass, field
from typing import Optional


@dataclass
class SkillGroup:
    category: str
    items: list[str]


@dataclass
class Experience:
    company: str
    title: str
    start: str
    end: str
    highlights: list[str] = field(default_factory=list)


@dataclass
class Education:
    school: str
    degree: str
    start: str
    end: str


@dataclass
class Project:
    name: str
    url: str
    description: str


@dataclass
class Resume:
    name: str
    title: str
    email: str
    phone: str
    github: str
    website: str
    summary: str
    skills: list[SkillGroup] = field(default_factory=list)
    experiences: list[Experience] = field(default_factory=list)
    education: list[Education] = field(default_factory=list)
    projects: list[Project] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict) -> "Resume":
        return cls(
            name=data["name"],
            title=data["title"],
            email=data["email"],
            phone=data["phone"],
            github=data["github"],
            website=data["website"],
            summary=data["summary"],
            skills=[SkillGroup(**s) for s in data.get("skills", [])],
            experiences=[Experience(**e) for e in data.get("experiences", [])],
            education=[Education(**e) for e in data.get("education", [])],
            projects=[Project(**p) for p in data.get("projects", [])],
        )
