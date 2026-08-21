from sqlalchemy import Column, Integer, String, DateTime

from app.database.connection import Base


class VisitDetail(Base):
    __tablename__ = "fos_visit_detail"

    job_id = Column(Integer, primary_key=True, nullable=False)
    visit_date = Column(DateTime)
    execution_date = Column(DateTime)
    completion_date = Column(DateTime)
    party_code = Column(String(7))
    sales_force_id = Column(String(6))
    status = Column(String(15))
    remarks = Column(String(500))
    last_updated_by = Column(String(10))
    last_updated_on = Column(DateTime)
    general_customer_id = Column(Integer)
    visit_revisit = Column(String(50))
    purpose_of_visit = Column(String(300))