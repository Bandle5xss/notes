from input import notes

print("Список заметок:")
for i, (title, _) in enumerate(notes, start=1):
    print(f"{i}. {title}")

choice = int(input("\nВведите номер заметки: "))

if 1 <= choice <= len(notes):
    title, description = notes[choice - 1]
    print(description)
else:
    print("Ошибка: неверный номер.")