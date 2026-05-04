from scraper import scraper
from formatter import formatter
import argparse

def main():
    # Parse arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("questionbankurl", type=str, help="The URL of the question bank. Use <questionnum> to indicate the number of the question. Example: \"https://example.org/question/<questionnum>\"")
    parser.add_argument("count", type=int, help="Number of questions in the current question bank.")
    parser.add_argument("headers", type=str, help="The HEADERS for the request.")
    parser.add_argument("post_body", type=str, help="The post_body for the request.")
    parser.add_argument("interval", type=int, help="The average interval between requests")
    args = parser.parse_args()

    # Display inputted values
    print("Inputted variables:")
    print(f"  Question bank URL: {args.questionbankurl}")
    print(f"  Count of question: {args.count}")
    print(f"  HEADERS: {args.headers}")
    print(f"  post_body: {args.post_body}")

    scraper(args.questionbankurl, args.count, args.headers, args.post_body, args.interval)

    formatter() #TODO

if __name__ == "__main__":
    main()