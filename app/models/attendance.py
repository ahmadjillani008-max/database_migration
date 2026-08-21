from sqlalchemy import Column, Integer, String, DateTime

from app.database.connection import Base


class Attendance(Base):
    __tablename__ = "d2c_attendance"

    d2c_id = Column(Integer, primary_key=True, nullable=False)
    emp_id = Column(Integer)
    sales_force_id = Column(String(15))
    location_name = Column(String(500))
    latitude = Column(String(50))
    longitude = Column(String(50))
    created_by = Column(Integer)
    created_on = Column(DateTime)
    image_url = Column(String(1000))
    picture_type = Column(String(20))
    check_in_date = Column(DateTime)
    check_in = Column(String(15))
    check_out_date = Column(DateTime)
    check_out = Column(String(15))
    checkout_latitude = Column(String(50))
    checkout_longitude = Column(String(50))
    checkout_location_name = Column(String(500))