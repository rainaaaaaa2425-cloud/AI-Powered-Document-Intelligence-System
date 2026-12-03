import argparse
import json
from dotenv import load_dotenv

load_dotenv()

from orchestrator import run_pipeline, run_on_folder


def main():
    parser = argparse.ArgumentParser(description="Document Intelligence Assistant")
    parser.add_argument("--file", help="Path to a single document")
    parser.add_argument("--folder", help="Path to a folder of documents")
    args = parser.parse_args()

    if args.file:
        result = run_pipeline(args.file)
        print(json.dumps(result, indent=2))
    elif args.folder:
        results = run_on_folder(args.folder)
        print(json.dumps(results, indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()