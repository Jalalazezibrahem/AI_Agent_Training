import os
from datetime import datetime
from dotenv import load_dotenv

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(255), nullable=False)
    industry = Column(String(255), nullable=False)
    business_goal = Column(Text, nullable=False)
    products = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    analyses = relationship("Analysis", back_populates="company")


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)

    customer_message = Column(Text, nullable=False)
    intent = Column(String(255))
    sentiment = Column(String(50))
    lead_score = Column(Integer)
    lead_status = Column(String(50))
    recommended_action = Column(Text)
    suggested_reply = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow)

    company = relationship("Company", back_populates="analyses")


def init_db():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        return db
    finally:
        pass


def create_company(company_name, industry, business_goal, products):
    db = SessionLocal()

    company = Company(
        company_name=company_name,
        industry=industry,
        business_goal=business_goal,
        products=products
    )

    db.add(company)
    db.commit()
    db.refresh(company)

    company_id = company.id
    db.close()

    return company_id


def get_companies():
    db = SessionLocal()

    companies = db.query(Company).order_by(Company.id.desc()).all()

    result = [
        (company.id, company.company_name, company.industry)
        for company in companies
    ]

    db.close()

    return result


def get_company(company_id):
    db = SessionLocal()

    company = db.query(Company).filter(Company.id == company_id).first()

    if company is None:
        db.close()
        return None

    result = {
        "id": company.id,
        "company_name": company.company_name,
        "industry": company.industry,
        "business_goal": company.business_goal,
        "products": company.products,
    }

    db.close()

    return result


def save_analysis(company_id, customer_message, result):
    db = SessionLocal()

    analysis = Analysis(
        company_id=company_id,
        customer_message=customer_message,
        intent=result.get("intent"),
        sentiment=result.get("sentiment"),
        lead_score=result.get("lead_score"),
        lead_status=result.get("lead_status"),
        recommended_action=result.get("recommended_action"),
        suggested_reply=result.get("suggested_reply")
    )

    db.add(analysis)
    db.commit()
    db.close()


def get_analyses(company_id):
    db = SessionLocal()

    analyses = (
        db.query(Analysis)
        .filter(Analysis.company_id == company_id)
        .order_by(Analysis.id.desc())
        .all()
    )

    result = [
        (
            item.customer_message,
            item.intent,
            item.sentiment,
            item.lead_score,
            item.lead_status,
            item.recommended_action,
            item.suggested_reply,
            item.created_at
        )
        for item in analyses
    ]

    db.close()

    return result