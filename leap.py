def is_leap_year(year: int) -> bool:
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

if __name__ == "__main__":
    print("\nДобро пожаловать в Определитель високосного года!")
    while True:
        raw = input("\nВведите год (для выхода введите 'q'): ").strip()
        if raw.lower() == 'q':
            print("\nДо свидания! 👋\n")
            break
        if not raw:
            print("⚠️  Ошибка: пустой ввод")
        else:
            try:
                year = int(raw)
                if year <= 0:
                    print("⚠️  Ошибка: год должен быть положительным числом")
                else:
                    if is_leap_year(year):
                        print(f"✅ {year} — високосный год")
                    else:
                        print(f"❌ {year} — не високосный")
            except ValueError:
                print("⚠️  Ошибка: введите целое число")