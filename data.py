import csv
import json
import logging

logging.basicConfig(
    filename="errors.log",
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class EmployeeCleaner:
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file
        self.data = []
        self.skipped = 0

    def is_valid(self, row):
        emp_id = (row.get("emp_id") or "").strip()
        name = (row.get("name") or "").strip()
        role = (row.get("role") or "").strip()

        if emp_id == "" or name == "" or role == "":
            logging.warning("Missing value: %s", dict(row))
            return False
        if not emp_id.startswith("E"):
            logging.warning("Invalid emp_id: %s", emp_id)
            return False
        return True

    def clean(self):
        try:
            with open(self.input_file, newline="") as f:
                for row in csv.DictReader(f):
                    if self.is_valid(row):
                        self.data.append({
                            "emp_id": row["emp_id"].strip(),
                            "name": row["name"].strip(),
                            "role": row["role"].strip(),
                        })
                    else:
                        self.skipped += 1
        except FileNotFoundError:
            logging.error("employees.csv file not found")
            print("no employees.csv file")
            return False
        return True

    def save(self):
        with open(self.output_file, "w") as f:
            json.dump(self.data, f, indent=4)

    def run(self):
        if self.clean():
            self.save()
            print("valid rows :", len(self.data))
            print("skipped rows:", self.skipped, "(see errors.log)")


cleaner = EmployeeCleaner("employees.csv", "employees.json")
cleaner.run()