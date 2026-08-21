from sqlalchemy.orm import Session

from app.models.attendance import Attendance
from app.seed.helpers import read_csv, convert_dates


def seed_attendance(db: Session):

    df = read_csv("data/attendance.csv")

    df = convert_dates(
        df,
        [
            "CREATED_ON",
            "CHECK_IN_DATE",
            "CHECK_OUT_DATE",
        ]
    )

    # Replace NaT (Not a Time) with None for PostgreSQL
    for column in ["CREATED_ON", "CHECK_IN_DATE", "CHECK_OUT_DATE"]:
        df[column] = df[column].astype(object)
        df[column] = df[column].where(df[column].notna(), None)


    for _, row in df.iterrows():

        attendance = Attendance(
            d2c_id=row["D2C_ID"],
            emp_id=row["EMP_ID"],
            sales_force_id=row["SALES_FORCE_ID"],
            location_name=row["LOCATION_NAME"],
            latitude=row["LATITUDE"],
            longitude=row["LONGITUDE"],
            created_by=row["CREATED_BY"],
            created_on=row["CREATED_ON"],
            image_url=row["IMAGE_URL"],
            picture_type=row["PICTURE_TYPE"],
            check_in_date=row["CHECK_IN_DATE"],
            check_in=row["CHECK_IN"],
            check_out_date=row["CHECK_OUT_DATE"],
            check_out=row["CHECK_OUT"],
            checkout_latitude=row["CHECKOUT_LATITUDE"],
            checkout_longitude=row["CHECKOUT_LONGITUDE"],
            checkout_location_name=row["CHECKOUT_LOCATION_NAME"],
        )

        db.add(attendance)

    print(f"{len(df)} Attendance records inserted successfully.")