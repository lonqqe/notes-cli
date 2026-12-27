"""Командный интерфейс notes-cli."""
import argparse, json, logging, sys
from pathlib import Path
from .analyzers import NoteBook
from .factories import create_tag_filter, create_date_filter, create_keyword_search
from .pipeline import NoteProcessor
from .logger import configure_logging

def build_parser():
    parser = argparse.ArgumentParser(description="Система управления заметками")
    parser.add_argument("--input", "-i", required=True, help="Входной JSON-файл")
    parser.add_argument("--output", "-o", default="data/output.json", help="Файл результата")
    parser.add_argument("--mode", "-m", choices=("process", "analyze", "stats"), default="process")
    parser.add_argument("--verbose", "-v", action="store_true")
    parser.add_argument("--tag")
    parser.add_argument("--after-date")
    parser.add_argument("--keyword")
    return parser

def run(args):
    logger = configure_logging(args.verbose)
    try:
        book = NoteBook.from_json(args.input)
        if args.mode == "stats":
            result = book.stats()
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0
        if args.mode == "analyze":
            filters = []
            if args.tag: filters.append(create_tag_filter(args.tag))
            if args.after_date: filters.append(create_date_filter(args.after_date))
            if args.keyword: filters.append(create_keyword_search(args.keyword))
            selected = NoteBook(NoteProcessor(filters).process(book))
            print(json.dumps(selected.analyze(), ensure_ascii=False, indent=2))
            return 0
        filters = []
        if args.tag: filters.append(create_tag_filter(args.tag))
        if args.after_date: filters.append(create_date_filter(args.after_date))
        if args.keyword: filters.append(create_keyword_search(args.keyword))
        result = NoteBook(NoteProcessor(filters).process(book))
        result.to_json(args.output)
        logger.info("Сохранено заметок: %d", len(result))
        return 0
    except FileNotFoundError as exc:
        logger.error("Файл не найден: %s", exc)
        return 1
    except PermissionError as exc:
        logger.error("Нет доступа к файлу: %s", exc)
        return 1
    except json.JSONDecodeError as exc:
        logger.error("Некорректный JSON: %s", exc)
        return 3
    except (ValueError, TypeError) as exc:
        logger.error("Ошибка данных: %s", exc)
        return 2

def main(argv=None):
    return run(build_parser().parse_args(argv))
