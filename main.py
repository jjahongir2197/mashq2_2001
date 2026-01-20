class Patient:
    def __init__(self, passport_id, name, age, problem):
        self.passport_id = passport_id
        self.name = name
        self.age = age
        self.problem = problem
        self.doctor = None
        self.bill = 0

    def info(self):
        doc = self.doctor.name if self.doctor else "Biriktirilmagan"
        return f"{self.name} | {self.age} yosh | Muammo: {self.problem} | Shifokor: {doc} | Hisob: {self.bill}"


class Doctor:
    def __init__(self, doctor_id, name, specialization, price):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.price = price
        self.patients = []

    def info(self):
        return f"{self.doctor_id} | {self.name} | {self.specialization} | Qabul narxi: {self.price}"


class Hospital:
    def __init__(self):
        self.patients = {}
        self.doctors = {}
        self.queue = []
        self.balance = 0

    # ---------- DOCTOR ----------
    def add_doctor(self, doctor):
        self.doctors[doctor.doctor_id] = doctor
        print("Shifokor qo‘shildi")

    def show_doctors(self):
        if not self.doctors:
            print("Shifokorlar yo‘q")
        for d in self.doctors.values():
            print(d.info())

    # ---------- PATIENT ----------
    def add_patient(self, patient):
        self.patients[patient.passport_id] = patient
        self.queue.append(patient)
        print("Bemor ro‘yxatga olindi va navbatga qo‘shildi")

    def show_patients(self):
        if not self.patients:
            print("Bemorlar yo‘q")
        for p in self.patients.values():
            print(p.info())

    # ---------- QUEUE ----------
    def show_queue(self):
        if not self.queue:
            print("Navbat bo‘sh")
        for i, p in enumerate(self.queue):
            print(i + 1, p.name, "-", p.problem)

    def call_next(self):
        if not self.queue:
            print("Navbat yo‘q")
            return None
        patient = self.queue.pop(0)
        print("Qabul qilinmoqda:", patient.name)
        return patient

    # ---------- ASSIGN ----------
    def assign_doctor(self, patient, doctor_id):
        if doctor_id in self.doctors:
            doctor = self.doctors[doctor_id]
            patient.doctor = doctor
            doctor.patients.append(patient)
            patient.bill += doctor.price
            self.balance += doctor.price
            print("Shifokor biriktirildi")
        else:
            print("Shifokor topilmadi")

    # ---------- BILL ----------
    def add_service(self, passport_id, service_name, price):
        if passport_id in self.patients:
            self.patients[passport_id].bill += price
            self.balance += price
            print(service_name, "qo‘shildi")

    # ---------- DISCHARGE ----------
    def discharge(self, passport_id):
        if passport_id in self.patients:
            patient = self.patients[passport_id]
            print("Bemor chiqarildi:", patient.name)
            del self.patients[passport_id]

    # ---------- REPORT ----------
    def report(self):
        print("\n===== KASALXONA HISOBOTI =====")
        print("Bemorlar soni:", len(self.patients))
        print("Shifokorlar soni:", len(self.doctors))
        print("Navbatdagi bemorlar:", len(self.queue))
        print("Balans:", self.balance, "so‘m")
        print("==============================")


# ================== MAIN MENU ==================

hospital = Hospital()

# DASTLABKI SHIFOKORLAR
hospital.add_doctor(Doctor("D1", "Aliyev", "Terapevt", 100000))
hospital.add_doctor(Doctor("D2", "Karimov", "Xirurg", 250000))
hospital.add_doctor(Doctor("D3", "Usmonova", "Nevropatolog", 180000))

while True:
    print("\n===== KASALXONA BOSHQARUV TIZIMI =====")
    print("1. Shifokorlar ro‘yxati")
    print("2. Bemor qo‘shish")
    print("3. Bemorlar ro‘yxati")
    print("4. Navbatni ko‘rish")
    print("5. Keyingi bemorni chaqirish")
    print("6. Xizmat qo‘shish (analiz, ukol)")
    print("7. Bemorni chiqarish")
    print("8. Hisobot")
    print("0. Chiqish")

    choice = input("Tanlang: ")

    if choice == "1":
        hospital.show_doctors()

    elif choice == "2":
        pid = input("Passport ID: ")
        name = input("Ism: ")
        age = int(input("Yosh: "))
        problem = input("Muammo: ")
        hospital.add_patient(Patient(pid, name, age, problem))

    elif choice == "3":
        hospital.show_patients()

    elif choice == "4":
        hospital.show_queue()

    elif choice == "5":
        patient = hospital.call_next()
        if patient:
            hospital.show_doctors()
            did = input("Shifokor ID: ")
            hospital.assign_doctor(patient, did)

    elif choice == "6":
        pid = input("Passport ID: ")
        service = input("Xizmat nomi: ")
        price = int(input("Narx: "))
        hospital.add_service(pid, service, price)

    elif choice == "7":
        pid = input("Passport ID: ")
        hospital.discharge(pid)

    elif choice == "8":
        hospital.report()

    elif choice == "0":
        print("Dastur yakunlandi")
        break

    else:
        print("Noto‘g‘ri tanlov")
