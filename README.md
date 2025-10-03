# GitHub Repository Analyzer

A Python script to analyze public repositories of any GitHub user.
The script can filter repositories by name using a regex, compute the top 3 programming languages, and save results to a JSON file.

---

## Features

* Fetches public repositories of a GitHub user via GitHub API.
* Optional filtering by repository name using a regular expression.
* Computes the top 3 most frequently used programming languages.
* Saves results in `output.json` in the current working directory.
* Provides a concise summary in the console.

---

## Installation

1. Clone this repository:

```bash
git clone https://github.com/your-username/github-repo-analyzer.git
cd github-repo-analyzer
```

2. Install dependencies (Python 3.7+ recommended):

```bash
pip install requests
```

---

## Usage

Run the script from the terminal:

```bash
python main.py --user <github_username> [--pattern <regex>] [--limit <number>]
```

**Arguments:**

* `--user` : GitHub username (required)
* `--pattern` : Regex to filter repository names (optional)
* `--limit` : Maximum number of repositories to fetch (default: 10)

**Example:**

```bash
python main.py --user vltkac --pattern csv
```

This will fetch repositories of user `vltkac` whose names match `csv` and save the results to `output.json`.

---

## Output

The script generates a file `output.json` with the following structure:

```json
{
    "name": "vltkac",
    "total_repositories_quantity": 9,
    "filtered_repositories": [
        "csv-age-calculator",
        "csv-json-converter"
    ],
    "top_3_most_commonly_used_languages": [
        "Python"
    ]
}
```

> This is an example output. Your actual results may vary depending on the user's repositories.

---

## Notes

* The `--pattern` argument is optional. If omitted, the script analyzes all repositories (up to the `--limit`).
* Make sure your GitHub username is correct.
* This script only works with **public repositories**.

---

## License

This project is licensed under the MIT License.
