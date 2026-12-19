import argparse
from datetime import date


def parse_date(value: str) -> date:
    try:
        day = date.fromisoformat(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Укажите дату в формате ГГГГ-ММ-ДД.") from error
    if day.isoformat() != value:
        raise argparse.ArgumentTypeError("Укажите дату в формате ГГГГ-ММ-ДД.")
    return day


def count_weekdays(start: date, end: date, excluded: set[date]) -> int:
    weeks, remaining = divmod((end - start).days + 1, 7)
    extra_weekdays = sum((start.weekday() + offset) % 7 < 5 for offset in range(remaining))
    excluded_weekdays = sum(start <= day <= end and day.weekday() < 5 for day in excluded)
    return weeks * 5 + extra_weekdays - excluded_weekdays


def main() -> None:
    parser = argparse.ArgumentParser(description="Подсчёт будней между двумя датами включительно.")
    parser.add_argument("start", type=parse_date, help="Начальная дата")
    parser.add_argument("end", type=parse_date, help="Конечная дата")
    parser.add_argument("--exclude", type=parse_date, action="append", default=[], help="Исключить дату")
    args = parser.parse_args()
    if args.end < args.start:
        parser.error("Конечная дата должна быть не раньше начальной.")
    print(count_weekdays(args.start, args.end, set(args.exclude)))


if __name__ == "__main__":
    main()
