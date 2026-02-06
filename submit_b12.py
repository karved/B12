#!/usr/bin/env python3
import hashlib
import hmac
import json
import os
import sys
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def read_env():
    server = os.environ.get("GITHUB_SERVER_URL", "")
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    return {
        "url": os.environ.get("B12_SUBMISSION_URL", "").strip(),
        "secret": os.environ.get("B12_SIGNING_SECRET", "").strip(),
        "name": os.environ.get("B12_NAME", "").strip(),
        "email": os.environ.get("B12_EMAIL", "").strip(),
        "resume_link": os.environ.get("B12_RESUME_LINK", "").strip(),
        "repository_link": f"{server}/{repo}" if server and repo else "",
        "action_run_link": f"{server}/{repo}/actions/runs/{run_id}" if server and repo and run_id else "",
    }


def main():
    env = read_env()
    required = [
        ("B12_SUBMISSION_URL", env["url"]),
        ("B12_SIGNING_SECRET", env["secret"]),
        ("B12_NAME", env["name"]),
        ("B12_EMAIL", env["email"]),
        ("B12_RESUME_LINK", env["resume_link"]),
        ("repository_link", env["repository_link"]),
        ("action_run_link", env["action_run_link"]),
    ]
    missing = [k for k, v in required if not v]
    if missing:
        print("Missing:", ", ".join(missing), file=sys.stderr)
        sys.exit(1)

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    payload = {
        "action_run_link": env["action_run_link"],
        "email": env["email"],
        "name": env["name"],
        "repository_link": env["repository_link"],
        "resume_link": env["resume_link"],
        "timestamp": timestamp,
    }
    body = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    sig = "sha256=" + hmac.new(env["secret"].encode(), body.encode(), hashlib.sha256).hexdigest()

    req = Request(env["url"], data=body.encode(), headers={"Content-Type": "application/json; charset=utf-8", "X-Signature-256": sig}, method="POST")
    try:
        with urlopen(req) as r:
            data = json.loads(r.read().decode())
    except HTTPError as e:
        sys.exit(f"B12 submission failed: HTTP {e.code} - {(e.read().decode() if e.fp else '')}")
    except URLError as e:
        sys.exit(f"B12 submission failed: {e.reason}")

    if not data.get("success"):
        sys.exit(f"B12 submission failed: {data}")
    print(data.get("receipt", ""))


if __name__ == "__main__":
    main()
