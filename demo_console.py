#!/usr/bin/env python3
"""Console demo of the OOP layer (no database, no GUI needed).

Shows classes/objects, class/static/instance methods, data structures,
encapsulation, inheritance (single + multiple), super(), polymorphism and
abstract base classes - the items assessed in Tasks 2-6.
"""
from datetime import date, datetime

from medicore.exceptions import ValidationError
from medicore.models import Appointment, Clinician, Entity, Patient, Person
from medicore.data.registry import Registry


def main() -> None:
    print("== Task 2/3: objects kept in a Registry (dict) ==")
    patients: Registry[Patient] = Registry("patient_number", "patient")
    for i, name in enumerate(["Fatmata Kamara", "Mohamed Sesay"], start=1):
        p = Patient(Patient.next_number(patients.codes()), name, "female" if i == 1 else "male",
                    date(1990 + i, 1, 1), "+232 76 000 00%d" % i, record_id=i)
        patients.add(p)
    doctor = Clinician("ST-00001", "Dr. Hawa Barrie", "Paediatrician", "Pediatrics",
                       "+232 77 000 111", "hawa@medicore.example", record_id=1)
    appt = Appointment("AP-00001", 1, 1, datetime.now(), "consultation", "Fever",
                       patient_name="Fatmata Kamara", clinician_name=doctor.full_name, record_id=1)

    print("\n== Task 6: polymorphism - one call, three behaviours ==")
    for entity in (*patients, doctor, appt):
        print(" ", entity.summary())

    print("\n== Task 5: inheritance ==")
    print("  MRO:", " -> ".join(c.__name__ for c in Patient.__mro__))
    print("  Patient is a Person:", isinstance(patients.get(1), Person))

    print("\n== Task 4: encapsulation ==")
    try:
        patients.get(1).phone = "not a phone"
    except ValidationError as exc:
        print("  Rejected by setter:", exc)

    print("\n== Task 6: abstract base class ==")
    try:
        Entity()
    except TypeError as exc:
        print("  Cannot instantiate:", exc)
    print("  Entity objects created so far:", Entity.objects_created())


if __name__ == "__main__":
    main()
