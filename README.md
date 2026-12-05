# placement-ztcg-internship
Security lab: secret scanning, a security policy and fake security logs.

## What this does
- Blocks `.env` files, private keys and bearer tokens before commit (Gitleaks)
- Explains how to report security problems ([SECURITY.md](SECURITY.md))
- Creates fake logs for practice (`scripts/generate_logs.py`)

Tested on Ubuntu (AWS EC2)

## Setup
```bash
git clone https://github.com/Jawairia-DevOps/placement-ztcg-internship.git
cd placement-ztcg-internship
curl -sSfL -o /tmp/g.tgz https://github.com/gitleaks/gitleaks/releases/download/v8.30.0/gitleaks_8.30.0_linux_x64.tar.gz
sudo tar -xzf /tmp/g.tgz -C /usr/local/bin gitleaks
git config core.hooksPath .githooks
```

## Generate logs
```bash
mkdir -p logs
python3 scripts/generate_logs.py > logs/security.log
```

## Test secret blocking (each commit must fail)
```bash
echo "DB_PASSWORD=fake123" > .env
git add -f .env
git commit -m "test env"
git rm -f --cached .env && rm .env

printf -- '-----BEGIN %s KEY-----\n' 'RSA PRIVATE' > t.txt
git add t.txt
git commit -m "test key"
git rm -f --cached t.txt && rm t.txt

echo "Bearer $(openssl rand -hex 24)" > t.txt
git add t.txt
git commit -m "test token"
git rm -f --cached t.txt && rm t.txt
```

## Branch protection (recommended for main)
- Require a pull request before merging
- Require 1 approval in team projects
- Block force pushes and branch deletion
