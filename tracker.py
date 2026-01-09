import argparse
import requests
import sys

BASE_URL = "http://127.0.0.1:8000"


def list_books():
    try:
        r = requests.get(f"{BASE_URL}/books", timeout=5)
        if r.status_code == 200:
            books = r.json()
            if not books:
                print("No books found.")
            for b in books:
                print(f"[{b['id']}] {b['title']} - {b['author']} ({b['status']})")
        else:
            print("Failed to fetch books")
            print("Status:", r.status_code)
            print("Response:", r.text)

    except Exception as e:
        print("Error while fetching books")
        print(e)


def add_book(args):
    payload = {
        "id": args.id,
        "title": args.title,
        "author": args.author,
        "status": args.status
    }

    try:
        r = requests.post(f"{BASE_URL}/books", json=payload, timeout=5)

        if r.status_code == 201:
            print("Book added successfully")
            print(r.json())
        else:
            print("Failed to add book")
            print("Status:", r.status_code)
            print("Response:", r.text)

    except Exception as e:
        print("Request failed")
        print(e)


def main():
    parser = argparse.ArgumentParser(description="Book Tracker CLI")
    subparsers = parser.add_subparsers(dest="command")

    # list command
    list_cmd = subparsers.add_parser("list")
    list_cmd.set_defaults(func=lambda _: list_books())

    # add command
    add_cmd = subparsers.add_parser("add")
    add_cmd.add_argument("--id", type=int, required=True)
    add_cmd.add_argument("--title", required=True)
    add_cmd.add_argument("--author", required=True)
    add_cmd.add_argument("--status", default="planned")
    add_cmd.set_defaults(func=add_book)

    args = parser.parse_args()

    if not hasattr(args, "func"):
        parser.print_help()
        sys.exit(1)

    args.func(args)


if __name__ == "__main__":
    main()