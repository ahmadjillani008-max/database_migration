import pandas as pd
from sqlalchemy.orm import Session

from app.models.user_info import UserInfo
from app.seed.helpers import read_csv, convert_dates


def seed_user_info(db: Session):

    df = read_csv("data/user_info.csv")

    df = convert_dates(
        df,
        [
            "START_DATE",
            "END_DATE",
            "CREATED_ON",
            "LAST_UPADATED_ON",
            "PROFILE_LOCK_DATE",
        ]
    )

    # Convert all NaN values to None
    df = df.astype(object)
    df = df.where(pd.notnull(df), None)

    for _, row in df.iterrows():

        user = UserInfo(
            sales_force_id=str(row["SALES_FORCE_ID"]) if row["SALES_FORCE_ID"] is not None else None,
            user_name=str(row["USER_NAME"]) if row["USER_NAME"] is not None else None,
            password=str(row["PASSWORD"]) if row["PASSWORD"] is not None else None,
            start_date=row["START_DATE"],
            end_date=row["END_DATE"],
            created_by=str(row["CREATED_BY"]) if row["CREATED_BY"] is not None else None,
            created_on=row["CREATED_ON"],
            last_update_by=str(row["LAST_UPDATE_BY"]) if row["LAST_UPDATE_BY"] is not None else None,
            last_upadated_on=row["LAST_UPADATED_ON"],
            device_id=str(row["DEVICE_ID"]) if row["DEVICE_ID"] is not None else None,
            ref_salesofficerid=row["REF_SALESOFFICERID"],
            emp_no=row["EMP_NO"],
            token_no=str(row["TOKEN_NO"]) if row["TOKEN_NO"] is not None else None,
            status=str(row["STATUS"]) if row["STATUS"] is not None else None,
            profile_lock_date=row["PROFILE_LOCK_DATE"],
            image_url=None,
            app_controll=str(row["APP_CONTROLL"]) if row["APP_CONTROLL"] is not None else None,
        )

        db.add(user)

    print(f"{len(df)} User records inserted successfully.")