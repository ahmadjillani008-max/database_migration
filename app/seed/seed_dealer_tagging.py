from sqlalchemy.orm import Session

from app.models.dealer_tagging import DealerTagging
from app.seed.helpers import read_csv


def seed_dealer_tagging(db: Session):

    df = read_csv("data/dealer_tagging.csv")

    for _, row in df.iterrows():

        dealer = DealerTagging(
            party_id=row["PARTY_ID"],
            party_code=row["PARTY_CODE"],
            shop_name=row["SHOP_NAME"],
            zone_desc=row["ZONE_DESC"],
            city_desc=row["CITY_DESC"],
            phase=row["PHASE"],
            cust_type_code=row["CUST_TYPE_CODE"],
            cust_type_desc=row["CUST_TYPE_DESC"],
            product_name=row["PRODUCT_NAME"],
            latitude=row["LATITUDE"],
            longitude=row["LONGITUDE"],
            address=row["ADDRESS"],
            location_name=row["LOCATION_NAME"],
            sales_force_id=row["SALES_FORCE_ID"],
        )

        db.add(dealer)

    print(f"{len(df)} Dealer Tagging records inserted successfully.")