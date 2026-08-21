import pandas as pd
from sqlalchemy.orm import Session

from app.models.visit_detail import VisitDetail
from app.seed.helpers import read_csv, convert_dates


def seed_visit_detail(db: Session):

    df = read_csv("data/visit_detail.csv")

    df = convert_dates(
        df,
        [
            "VISIT_DATE",
            "EXECUTION_DATE",
            "COMPLETION_DATE",
            "LAST_UPDATED_ON"
        ]
    )

    records = []

    for _, row in df.iterrows():

        record = VisitDetail(
            job_id=row["JOB_ID"],
            visit_date=row["VISIT_DATE"],
            execution_date=row["EXECUTION_DATE"],
            completion_date=row["COMPLETION_DATE"],
            party_code=row["PARTY_CODE"],
            sales_force_id=row["SALES_FORCE_ID"],
            status=row["STATUS"],
            remarks=row["REMARKS"],
            last_updated_by=row["LAST_UPDATED_BY"],
            last_updated_on=row["LAST_UPDATED_ON"],
            general_customer_id=row["GENERAL_CUSTOMER_ID"],
            visit_revisit=row["VISIT_REVISIT"],
            purpose_of_visit=row["PURPOSE_OF_VISIT"],
        )

        records.append(record)

    db.add_all(records)

    print(f"{len(records)} Visit Detail records inserted successfully.")