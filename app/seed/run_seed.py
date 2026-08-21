from app.database.connection import SessionLocal

from app.seed.seed_visit_detail import seed_visit_detail
from app.seed.seed_attendance import seed_attendance
from app.seed.seed_dealer_tagging import seed_dealer_tagging
from app.seed.seed_user_info import seed_user_info


def main():

    db = SessionLocal()

    try:

        print("Seeding Visit Detail...")
        seed_visit_detail(db)

        print("Seeding Attendance...")
        seed_attendance(db)

        print("Seeding Dealer Tagging...")
        seed_dealer_tagging(db)

        print("Seeding User Info...")
        seed_user_info(db)

        # Commit everything only once
        db.commit()

        print("\nAll data seeded successfully!")

    except Exception as e:

        db.rollback()
        print(f"\nError while seeding: {e}")

    finally:

        db.close()


if __name__ == "__main__":
    main()