import os
import requests
import collections
import re
import argparse
import json


def get_arguments():
    parser = argparse.ArgumentParser()

    parser.add_argument('--user', type=str, required=True, help='GitHub user nickname')
    parser.add_argument('--pattern', type=str, required=False, help='Regex to filter repositories names to search')
    parser.add_argument('--limit', type=int, default=10, help='Limit of amount of repositories')

    return parser.parse_args()


def get_user_repositories_data(username: str):
    response = requests.get(f'https://api.github.com/users/{username}/repos')
    data_json = response.json()

    if not data_json:
        raise ValueError('No repositories found.')

    return data_json


def filter_repositories_data(data_json: list, pattern: str):
    return list(filter(lambda repo: re.findall(pattern, repo['name']), data_json))


def get_language_stats(data_json: list):
    lang_appears = (collections.Counter(repository['language'] for repository in data_json)).most_common(3)
    return list(map(lambda t: t[0], lang_appears))


def save_user_data(username: str, total_repos_qty: int, filtered_repositories: list, top_3_most_common_langs: list, verbose=False):
    path = os.getcwd()

    data = {
        "name": username,
        "total_repositories_quantity": total_repos_qty,
        "filtered_repositories": [repo['name'] for repo in filtered_repositories],
        "top_3_most_commonly_used_languages": top_3_most_common_langs
    }

    with open(f'{path}\\output.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f'output.json saved to {path}')

    if verbose:
        print(data)


def main():
    args = get_arguments()

    user = args.user
    pattern = args.pattern
    limit = args.limit

    initial_data = get_user_repositories_data(user)
    total_repos_qty = len(initial_data)
    initial_data = initial_data[:limit + 1]

    if pattern:
        filtered_repos = filter_repositories_data(initial_data, pattern)
        top_3_langs = get_language_stats(filtered_repos)
    else:
        filtered_repos = initial_data
        top_3_langs = get_language_stats(initial_data)

    save_user_data(user, total_repos_qty, filtered_repos, top_3_langs, True)


if __name__ == '__main__':
    main()