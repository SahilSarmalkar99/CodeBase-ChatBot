import requests
import os
from dotenv import load_dotenv
from GenAIBot import bot

load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

def gitBot(owner, repo, query):
    url = f"https://api.github.com/repos/{owner}/{repo}/contents"
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "CodeBaseChatBot"
    }

    def fetch_all(url):
        """Recursively fetch all code files from a GitHub repo."""
        res = requests.get(url, headers=headers)
        res.raise_for_status()
        items = res.json()

        code_files = []
        for item in items:
            if item["type"] == "file":
 
                if item["name"].endswith((
                    '.py', '.js', '.java', '.cpp', '.ts', '.html', '.css', '.json', '.md'
                )):
                    file_data = requests.get(item["download_url"], headers=headers)
                    file_data.raise_for_status()
                    content = file_data.text.strip()
                    if content:
                        code_files.append({
                            "name": item["name"],
                            "content": content
                        })
            elif item["type"] == "dir":
                code_files.extend(fetch_all(item["url"]))
        return code_files

    code_files = fetch_all(url)
    print(f"✅ Total code files fetched: {len(code_files)}")
    if not code_files:
        raise ValueError("No code files found in the repository!")


    for i, f in enumerate(code_files[:3]):
        print(f"📄 Sample file {i+1}: {f['name']} (length={len(f['content'])})")


    non_empty_files = [f["content"] for f in code_files if f["content"].strip()]
    if not non_empty_files:
        raise ValueError("All fetched files were empty or unreadable.")

    response = bot(non_empty_files, query)
    return response
