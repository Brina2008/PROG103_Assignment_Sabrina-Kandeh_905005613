CLINIC_NAME   = "Community Health Clinic - Sierra Leone"
MAX_SIZE      = 50
PRIORITY_RANK = {"Emergency": 1, "Pregnant": 2, "Normal": 3}

queue      = []
served     = []
id_counter = 1


#Utilities

def new_id():
    global id_counter
    pid = f"P-{id_counter:03d}"
    id_counter += 1
    return pid

def next_queue_number():
    return len(queue) + len(served) + 1

def resort():
    queue.sort(key=lambda p: (PRIORITY_RANK[p["category"]], p["time_arrived"]))

def position_of(pid):
    for i, p in enumerate(queue):
        if p["patient_id"] == pid:
            return i + 1


#Input Helpers(Reducing error input)

def ask_name():
    while True:
        name = input("  Full name    : ").strip()
        if name and name.replace(" ", "").isalpha():
            return name.title()
        print("  Sorry! Name must contain letters only. Please try again.")

def ask_age():
    while True:
        try:
            age = int(input("  Age    : "))
            if 0 <= age <= 90:
                return age
            print(" Please try again, Age must be between 0 and 90.")
        except ValueError:
            print("  That doesn't look like a number, Please try again.")

def ask_complaint():
    while True:
        complaint = input("  Complaint    : ").strip()
        if complaint and not complaint.isdigit():
            return complaint.capitalize()
        print("  Please describe the complaint properly.")

def ask_time():
    while True:
        time = input("  Time arrived (HH:MM) : ").strip()
        if (len(time) == 5 and time[2] == ":" and
                time[:2].isdigit() and time[3:].isdigit() and
                0 <= int(time[:2]) <= 23 and 0 <= int(time[3:]) <= 59):
            return time
        print("  Please enter a valid time like 09:30 (Am or Pm).")

def ask_category():
    while True:
        print("\n  Category:")
        print("    1. Emergency   2. Pregnant   3. Normal")
        pick = input("  Choose (1/2/3) : ").strip()
        category = {"1": "Emergency", "2": "Pregnant", "3": "Normal"}.get(pick)
        if category:
            return category
        print("  Please enter 1, 2, or 3.")


#Menu display

def show_menu():
    print("\n" + "=" * 50)
    print(f"  {CLINIC_NAME}")
    print("=" * 50)
    print("  1. Register Patient")
    print("  2. View Queue")
    print("  3. Call Next Patient")
    print("  4. Search Patient")
    print("  5. View Served Patients")
    print("  6. Queue Summary")
    print("  7. Exit")
    print("-" * 50)


#Register function

def register_patient():
    print("\n  Hello! Let's get this patient registered.\n")

    if len(queue) >= MAX_SIZE:
        print("  Sorry, the queue is full right now.")
        return

    name      = ask_name()
    age       = ask_age()
    complaint = ask_complaint()
    time      = ask_time()
    category  = ask_category()

    patient = {
        "queue_number" : next_queue_number(),
        "patient_id"   : new_id(),
        "name"         : name,
        "age"          : age,
        "complaint"    : complaint,
        "time_arrived" : time,
        "category"     : category,
        "status"       : "Waiting",
    }

    queue.append(patient)
    resort()

    pos = position_of(patient["patient_id"])
    print(f"\n  {name} has been registered successfully!")
    print(f"  Patient ID   : {patient['patient_id']}")
    print(f"  Queue Number : {patient['queue_number']}")
    print(f"  Category     : {category}")
    print(f"  Arrived      : {time}")
    print(f"  Position     : {pos} of {len(queue)} in line")


#View Queue function

def view_queue():
    print("\n  Current Waiting List\n")
    if not queue:
        print("  Nobody is waiting right now.")
        return

    print(f"  {'#':<4} {'ID':<8} {'Name':<22} {'Age':<5} {'Category':<12} {'In':<6} Complaint")
    print("  " + "-" * 74)
    for i, p in enumerate(queue, 1):
        tag = "  < next" if i == 1 else ""
        print(f"  {i:<4} {p['patient_id']:<8} {p['name']:<22} {p['age']:<5} "
              f"{p['category']:<12} {p['time_arrived']:<6} {p['complaint']}{tag}")

    print(f"\n  {len(queue)} patient(s) waiting.")


#Call to next queue

def call_next():
    if not queue:
        print("\n  The queue is empty, no one to call.")
        return

    p = queue.pop(0)
    p["status"] = "Served"
    served.append(p)

    print(f"\n  >> Calling: {p['name'].upper()} (Ticket #{p['queue_number']}) <<")
    print(f"  Category  : {p['category']}")
    print(f"  Complaint : {p['complaint']}")
    print(f"  Arrived   : {p['time_arrived']}")
    if queue:
        print(f"\n  Next up   : {queue[0]['name']} ({queue[0]['category']})")
    print(f"  Still waiting: {len(queue)}")


#Seacrhing for patient function

def search_patient():
    print("\n  Search by name or patient ID.\n")
    term = input("  Search: ").strip().lower()
    if not term:
        print("  Please enter something to search.")
        return

    results = [p for p in queue + served
               if term in p["patient_id"].lower() or term in p["name"].lower()]

    if not results:
        print(f"  No patient found matching '{term}'.")
        return

    for p in results:
        print(f"\n  {p['name']}  |  {p['patient_id']}  |  Age {p['age']}  "
              f"|  {p['category']}  |  Arrived {p['time_arrived']}  "
              f"|  {p['complaint']}  |  {p['status']}")
        print("  " + "-" * 60)


#Patient served

def view_served():
    print("\n  Patients Seen Today\n")
    if not served:
        print("  No patients have been seen yet.")
        return

    counts = {cat: 0 for cat in PRIORITY_RANK}
    print(f"  {'ID':<8} {'Name':<22} {'Age':<5} {'Category':<12} {'In':<6} Complaint")
    print("  " + "-" * 68)

    for p in served:
        print(f"  {p['patient_id']:<8} {p['name']:<22} {p['age']:<5} "
              f"{p['category']:<12} {p['time_arrived']:<6} {p['complaint']}")
        counts[p["category"]] += 1

    print(f"\n  Total seen: {len(served)}")
    for cat in ["Emergency", "Pregnant", "Normal"]:
        if counts[cat]:
            print(f"  {cat:<12}: {counts[cat]}")


#Summary

def summary():
    print("\n  Today's Queue Summary\n")
    print(f"  Registered today : {len(queue) + len(served)}")
    print(f"  Waiting          : {len(queue)}")
    print(f"  Served           : {len(served)}")

    if queue:
        cats = {}
        for p in queue:
            cats[p["category"]] = cats.get(p["category"], 0) + 1
        print("\n  Waiting by category:")
        for cat in ["Emergency", "Pregnant", "Normal"]:
            if cat in cats:
                print(f"    {cat:<12}: {cats[cat]}")
        n = queue[0]
        print(f"\n  Next patient : {n['name']} | {n['category']} | Q#{n['queue_number']}")


#Main

def main():
    print(f"\n  Welcome to {CLINIC_NAME}")

    actions = {
        "1": register_patient,
        "2": view_queue,
        "3": call_next,
        "4": search_patient,
        "5": view_served,
        "6": summary,
    }

    while True:
        show_menu()
        choice = input("  Your choice: ").strip()

        if choice == "7":
            print("\n  Thank you. Have a great day!\n")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("  Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
