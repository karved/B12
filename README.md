# B12 Application Submission

GitHub Action that POSTs a signed payload to B12. All inputs come from GitHub (secrets + run env).

## Setup

**Repo → Settings → Secrets and variables → Actions.** Add these repository secrets (they cannot be pushed; set them in the UI after the repo exists):

| Secret | Value |
|--------|--------|
| `B12_SUBMISSION_URL` | Submission endpoint (e.g. `https://b12.io/apply/submission`) |
| `B12_SIGNING_SECRET` | HMAC-SHA256 signing secret |
| `B12_NAME` | Your full name |
| `B12_EMAIL` | Your email |
| `B12_RESUME_LINK` | Resume URL (PDF, HTML, or LinkedIn) |

`repository_link` and `action_run_link` are built from the run env (`GITHUB_SERVER_URL`, `GITHUB_REPOSITORY`, `GITHUB_RUN_ID`); no config needed.

## Push to GitHub

1. Create a new repository on GitHub (empty, no README/.gitignore).
2. In this folder:
   ```bash
   git init
   git add .
   git commit -m "Add B12 submission script and workflow"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

## Run

Trigger: push to `main`/`master` or **Actions → Submit to B12 → Run workflow**.  
On success, the **Submit to B12** step prints the receipt between `--- RECEIPT ... ---` and `--- END RECEIPT ---`. Copy that line into the B12 confirmation field.
