
import random

random.seed(42)

employees = [
    {"name": "E1", "wage": 100, "max_hours": 40},
    {"name": "E2", "wage": 110, "max_hours": 40},
    {"name": "E3", "wage": 95, "max_hours": 40},
    {"name": "E4", "wage": 120, "max_hours": 40},
    {"name": "E5", "wage": 105, "max_hours": 40},
    {"name": "E6", "wage": 90, "max_hours": 40},
    {"name": "E7", "wage": 115, "max_hours": 40},
    {"name": "E8", "wage": 100, "max_hours": 40},
    {"name": "E9", "wage": 95, "max_hours": 40}
]

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
shifts = ["Morning", "Evening", "Night"]

staff_required = 2
shift_hours = 8

population_size = 100
generations = 300
mutation_rate = 0.08

preferences = {
    0: [("Mon", "Morning"), ("Tue", "Morning")],
    1: [("Mon", "Evening"), ("Wed", "Evening")],
    2: [("Tue", "Morning"), ("Thu", "Night")],
    3: [("Wed", "Morning"), ("Fri", "Morning")],
    4: [("Thu", "Evening"), ("Sat", "Evening")],
    5: [("Mon", "Night"), ("Fri", "Night")],
    6: [("Sat", "Morning"), ("Sun", "Morning")],
    7: [("Tue", "Evening"), ("Sun", "Evening")],
    8: [("Wed", "Night"), ("Sun", "Night")]
}

unavailable = {
    0: [("Sun", "Night")],
    1: [("Sat", "Morning")],
    2: [("Mon", "Evening")],
    3: [("Tue", "Night")],
    4: [("Wed", "Morning")],
    5: [("Thu", "Evening")],
    6: [("Fri", "Night")],
    7: [("Sat", "Night")],
    8: [("Mon", "Morning")]
}

slots = [
    (day, shift)
    for day in days
    for shift in shifts
    for _ in range(staff_required)
]

def create_schedule():
    return [
        random.randrange(len(employees))
        for _ in slots
    ]

def fitness(schedule):
    cost = 0
    penalty = 0
    reward = 0

    hours = [0] * len(employees)
    worked_days = [set() for _ in employees]
    assigned = {}

    for emp_id, (day, shift) in zip(schedule, slots):

        emp = employees[emp_id]

        cost += emp["wage"] * shift_hours
        hours[emp_id] += shift_hours

        if (day, shift) in unavailable.get(emp_id, []):
            penalty += 100000

        if (day, shift) in preferences.get(emp_id, []):
            reward += 500

        if day in worked_days[emp_id]:
            penalty += 100000

        worked_days[emp_id].add(day)

        assigned.setdefault((day, shift), []).append(emp_id)

    for i, emp in enumerate(employees):
        if hours[i] > emp["max_hours"]:
            penalty += (hours[i] - emp["max_hours"]) * 10000

    for group in assigned.values():
        if len(group) != len(set(group)):
            penalty += 100000

    return cost + penalty - reward


def selection(population):
    candidates = random.sample(population, 3)
    return min(candidates, key=fitness)


def crossover(parent1, parent2):
    point = random.randint(1, len(slots) - 1)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    return child1, child2


def mutation(schedule):
    for i in range(len(schedule)):
        if random.random() < mutation_rate:
            schedule[i] = random.randrange(len(employees))

    return schedule


def genetic_algorithm():

    population = [
        create_schedule()
        for _ in range(population_size)
    ]

    best_schedule = None

    for generation in range(generations):

        population.sort(key=fitness)

        if best_schedule is None or fitness(population[0]) < fitness(best_schedule):
            best_schedule = population[0][:]

        new_population = population[:5]

        while len(new_population) < population_size:

            parent1 = selection(population)
            parent2 = selection(population)

            child1, child2 = crossover(parent1, parent2)

            new_population.append(mutation(child1))

            if len(new_population) < population_size:
                new_population.append(mutation(child2))

        population = new_population

    return best_schedule


def display_schedule(schedule):

    total_cost = 0
    hours = [0] * len(employees)

    print("\nOPTIMIZED EMPLOYEE SCHEDULE")

    for day in days:
        print("\n", day)

        for shift in shifts:

            assigned = []

            for emp_id, (d, s) in zip(schedule, slots):
                if d == day and s == shift:
                    assigned.append(emp_id)

            names = [employees[i]["name"] for i in assigned]

            print(shift, ":", ", ".join(names))

    for emp_id, (day, shift) in zip(schedule, slots):
        hours[emp_id] += shift_hours
        total_cost += employees[emp_id]["wage"] * shift_hours

    print("\nEMPLOYEE WORKING HOURS")

    for i, emp in enumerate(employees):
        print(emp["name"], ":", hours[i], "hours")

    print("\nTotal Labour Cost:", total_cost)


best_schedule = genetic_algorithm()

print("Best Fitness:", fitness(best_schedule))
display_schedule(best_schedule)
