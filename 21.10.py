journal = []

subjects = ["рус", "мат", "лит", 'физ']


def add_subject(subject_name):
    subject_name = subject_name[:3]
    subjects.append(subject_name)
    for i in journal:
        i.append(0)

def add_student():
    journal.append([])
    for i in subjects:
        journal[len(journal)-1].append(0)

def remove_student(index):
    journal.pop(index-1)

# def del_subject(subject):
#     index = subjects.index(subject)
# for i


def change_mark(number, subject, mark):
    index = subjects.index(subject)
    journal[number-1][index] =mark

def show_journal():
    print("№", end ="")
    for i in subjects:
        print(f"\t| {i}", end="")
    print()
    for i in range (len(journal)):
        print(i+1, end="\t")
        for j in range(len(journal[i])):
            print("| ", journal[i][j], end="\t")
        print()

def best_student():
    best_index = -1
    best_summa = 0
    for i in range(len(journal)):
        if sum(journal[i])>best_summa
            best_index = i
    return best_index+1

def start_menu():
    variant =int(input(
        '''
        1. Вывод журнала
        2. Добавление студента
        3. Добавление дисциплины
        4. Удаление студента
        5. Замена оценки
        6. Выйти
        '''
    ))
    match variant:
        case 1: show_journal()
        case 2: add_student()
        case 3: add_subject(input("Введите наименование дисциплины"))
        case 4: remove_student(input("Введите номер студента"))
        case 5:
            number = input("Введите номер студента")
            subject = input("Введите наименование дисциплины")
            mark = input("Введите оценку")
            change_mark(number, subject, mark)
        case 6:
            exit()
        case _: start_menu()


if __name__ == '__main__':
    while True:
        start_menu()


