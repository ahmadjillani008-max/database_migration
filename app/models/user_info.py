from sqlalchemy import Column, Integer, String, DateTime

from app.database.connection import Base


class UserInfo(Base):
    __tablename__ = "fos_user_info"

    sales_force_id = Column(String(6), primary_key=True, nullable=False)
    user_name = Column(String(25), nullable=False)
    password = Column(String(15), nullable=False)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    created_by = Column(String(7))
    created_on = Column(DateTime)
    last_update_by = Column(String(7))
    last_upadated_on = Column(DateTime)
    device_id = Column(String(30))

    # Extra column from CSV
    ref_salesofficerid = Column(Integer)

    emp_no = Column(Integer)
    token_no = Column(String(500))
    status = Column(String(1))
    
    profile_lock_date = Column(DateTime)

    # Oracle-only column (not present in CSV)
    image_url = Column(String(1000))

    app_controll = Column(String(20))