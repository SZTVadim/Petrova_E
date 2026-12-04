# ЗАДАНИЕ 1


def find_log_entries(log_type):
    with open("C:/Users/Katyu/PycharmProjects/PythonProject/Petrova_E/data_test/application.log", "r") as my_file:
        for line in my_file:
            if log_type in line:
                print(line)


find_log_entries("ERROR")


# ЗАДАНИЕ 2. Генератор талонов для автосервиса


def service_tickets(total):
    for number in range(1, total + 1):
        yield f"Талон №{number}"


for ticket in service_tickets(3):
    print(ticket)
