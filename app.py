import argparse
from database import Database
from loader import DataLoader
from analytics import Analytics
from formatter import Formatter


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--students", required=True)
    parser.add_argument("--rooms", required=True)
    parser.add_argument("--format", choices=["json", "xml"], required=True)
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--user", default="root")
    parser.add_argument("--password", default="")
    parser.add_argument("--database", required=True)

    args = parser.parse_args()

    db = Database(args.host, args.user, args.password, args.database)

    loader = DataLoader(db)
    loader.load(args.rooms, args.students)

    analytics = Analytics(db)

    result = {
        "students_per_room": analytics.students_per_room(),
        "min_avg_age": analytics.rooms_min_avg_age(),
        "max_age_diff": analytics.rooms_max_age_diff(),
        "mixed_sex_rooms": analytics.rooms_mixed_sex(),
        "index_sql": analytics.index_sql()
    }

    print("List of rooms and the number of students in each of them:")
    for row in result["students_per_room"]:
        print(f"   {row['name']}: {row['student_count']} students")

    print("\n5 rooms with the smallest average age of students:")
    for row in result["min_avg_age"]:
        print(f"   {row['name']}: {row['avg_age']}")

    print("\n5 rooms with the largest difference in the age of students:")
    for row in result["max_age_diff"]:
        print(f"   {row['name']}: {row['age_diff']}")

    print("\nList of rooms where different-sex students live:")
    for row in result["mixed_sex_rooms"]:
        print(f"   {row['name']}")

    if args.format == "json":
        print(Formatter.to_json(result))
    else:
        print(Formatter.to_xml(result))

    db.close()


if __name__ == "__main__":
    main()
