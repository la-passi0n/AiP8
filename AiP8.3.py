students = {
    "Иванов": {"английский", "французский", "китайский"},
    "Петров": {"английский", "немецкий", "испанский"},
    "Сидоров": {"китайский", "японский", "корейский"},
    "Козлов": {"английский", "китайский", "арабский"},
    "Смирнов": {"французский", "итальянский"},
    "Попов": {"английский", "китайский", "хинди"},
    "Васильев": {"немецкий", "французский"},
    "Николаев": {"китайский", "английский", "испанский", "французский"}
}

for student, languages in students.items():
    print(f"{student}: {', '.join(sorted(languages))}")

all_languages = set()

for languages in students.values():
    for language in languages:
        all_languages.add(language)

print(f"a) Всего различных языков: {len(all_languages)}")

sorted_languages = sorted(all_languages)
for language in sorted_languages:
    print(f"- {language}")

chinese_speakers = []
for student, languages in students.items():
    if "китайский" in languages:
        chinese_speakers.append(student)

if chinese_speakers:
    print("Студенты, знающие китайский:")
    for student in sorted(chinese_speakers):
        print(f"- {student}")
else:
    print("Нет студентов, знающих китайский язык")