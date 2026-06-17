class Hospital:
    def __init__(self):
        self.patients = {}   # {id: name}
        self.doctors = {}    # {id: name}
        self.appointments = []  # list of tuples (patient_id, doctor_id)

    def add_patient(self):
        pid = input("Enter Patient ID: ")
        name = input("Enter Patient Name: ")
        self.patients[pid] = name
        print("✅ Patient added successfully!\n")

    def add_doctor(self):
        did = input("Enter Doctor ID: ")
        name = input("Enter Doctor Name: ")
        self.doctors[did] = name
        print("✅ Doctor added successfully!\n")

    def book_appointment(self):
        pid = input("Enter Patient ID: ")
        did = input("Enter Doctor ID: ")

        if pid not in self.patients:
            print("❌ Patient not found!\n")
            return

        if did not in self.doctors:
            print("❌ Doctor not found!\n")
            return

        self.appointments.append((pid, did))
        print("✅ Appointment booked successfully!\n")

    def view_patients(self):
        print("\n👨‍⚕️ Patients List:")
        for pid, name in self.patients.items():
            print(f"{pid} - {name}")
        print()

    def view_doctors(self):
        print("\n🩺 Doctors List:")
        for did, name in self.doctors.items():
            print(f"{did} - {name}")
        print()

    def view_appointments(self):
        print("\n📅 Appointments:")
        for pid, did in self.appointments:
            print(f"{self.patients[pid]} → Dr. {self.doctors[did]}")
        print()


def main():
    hospital = Hospital()

    while True:
        print("===== HOSPITAL MENU =====")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. Book Appointment")
        print("4. View Patients")
        print("5. View Doctors")
        print("6. View Appointments")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            hospital.add_patient()
        elif choice == '2':
            hospital.add_doctor()
        elif choice == '3':
            hospital.book_appointment()
        elif choice == '4':
            hospital.view_patients()
        elif choice == '5':
            hospital.view_doctors()
        elif choice == '6':
            hospital.view_appointments()
        elif choice == '7':
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice!\n")


if __name__ == "__main__":
    main()