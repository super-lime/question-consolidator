# Automatic Question Consolidator

# Features

- Retrieve questions in a large batch from dynamic question banks.
- Save the questions in one PDF for ease of use. (Refactoring, will be available in a few days)
- Customizable HEADERS, post_body for a wider use case including authentication.
- Customizable delay interval between requests for avoiding rate-limiting.

# Note

> This tool was originally built for personal use, with hard coded values and structure. Since I find potentially useful for other use cases, I am currently refactoring and restructuring the project to a more maintainable state. The refactoring process should be done in a few days.

## Usage
```bash
python main.py <question bank url> <number of questions> <HTTP HEADERS string> <post_body> <interval>



