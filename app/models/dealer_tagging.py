from sqlalchemy import Column, Integer, String

from app.database.connection import Base


class DealerTagging(Base):
    __tablename__ = "fos_dealer_taging"

    party_id = Column(Integer, primary_key=True)
    party_code = Column(String(50))

    # Extra column from CSV
    shop_name = Column(String(255))

    zone_desc = Column(String(100))
    city_desc = Column(String(100))
    phase = Column(String(10))
    cust_type_code = Column(String(10))
    cust_type_desc = Column(String(20))
    product_name = Column(String(200))
    latitude = Column(String(50))
    longitude = Column(String(50))
    address = Column(String(500))
    location_name = Column(String(200))
    sales_force_id = Column(String(200))