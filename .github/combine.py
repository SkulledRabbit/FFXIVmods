"""Collects the repo.json of every plugin in plugins.json into one, and lists the plugins in the README."""
import json, pathlib, re, sys, urllib.request

root = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ["Name", "InternalName", "AssemblyVersion", "DalamudApiLevel", "Punchline", "Description", "RepoUrl",
            "DownloadLinkInstall", "DownloadLinkUpdate"]


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"Cache-Control": "no-cache"}), timeout=30) as r:
        return r.read()


def load(repo):
    entries = json.loads(fetch(f"https://raw.githubusercontent.com/{repo}/HEAD/repo.json"))
    if not isinstance(entries, list) or not entries:
        raise ValueError("repo.json has no plugins in it")
    for e in entries:
        missing = [k for k in REQUIRED if not e.get(k)]
        if missing:
            raise ValueError(f"missing {', '.join(missing)}")
        # An entry with a broken download would only fail once someone presses Install.
        for link in {e["DownloadLinkInstall"], e["DownloadLinkUpdate"]}:
            if not link.startswith("https://") or fetch(link)[:2] != b"PK":
                raise ValueError(f"{link} is not a zip")
    return entries


def section(e, info):
    lines = [f"### [{e['Name']}]({e['RepoUrl']})", "", f"**{e['Punchline']}**", "", e["Description"], ""]
    facts = [f"[Project page and guide]({e['RepoUrl']}#readme)"]
    if info.get("needs"):
        facts.append(f"Needs {info['needs']}")
    if info.get("command"):
        facts.append(f"Command: `{info['command']}`")
    facts.append(f"Version {e['AssemblyVersion']}")
    return "\n".join(lines + [" · ".join(facts), ""])


def main():
    out = root / "repo.json"
    before = json.loads(out.read_text(encoding="utf-8")) if out.exists() else []
    combined, sections, failed = [], [], []
    for info in json.loads((root / "plugins.json").read_text(encoding="utf-8")):
        repo = info["repo"]
        try:
            entries = load(repo)
        except Exception as problem:
            failed.append(repo)
            print(f"::error::{repo}: {problem}")
            # Keep what was there, so one broken plugin doesn't vanish from everyone's list.
            entries = [e for e in before if e["RepoUrl"].lower() == f"https://github.com/{repo}".lower()]
        for e in entries:
            if any(c["InternalName"].lower() == e["InternalName"].lower() for c in combined):
                failed.append(repo)
                print(f"::error::{repo}: {e['InternalName']} is already in the list")
                continue
            combined.append(e)
            sections.append(section(e, info))
    out.write_text(json.dumps(combined, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8")
    new, n = re.subn(r"(<!-- plugins -->\n).*?(<!-- /plugins -->)", lambda m: m[1] + "\n" + "\n".join(sections) + "\n" + m[2], text, flags=re.S)
    assert n == 1, "README.md needs one <!-- plugins --> ... <!-- /plugins --> block"
    readme.write_text(new, encoding="utf-8")
    print(f"{len(combined)} plugins: {', '.join(e['Name'] + ' ' + e['AssemblyVersion'] for e in combined)}")
    return 1 if failed else 0


sys.exit(main())
