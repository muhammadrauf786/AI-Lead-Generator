# AI Lead Generator

A Sales Automation pipeline that scrapes business directories, crawls their homepages, and uses AI to qualify leads based on a specific B2B service offering.

## Features
- **Robust Crawling:** Enforces strict timeouts (`timeout=5`) and bypasses bad SSL certs (`verify=False`) so the batch job never hangs on broken websites.
- **LLM Qualification:** Acts as an SDR (Sales Development Rep), scoring leads 1-10 based on how likely they are to need your service.
- **CSV Export:** Outputs a ranked list of businesses you should contact first.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.main --query "Plumbers" --location "Austin" --service "Web Design"
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes. Unsolicited outreach and scraping directories may violate anti-spam laws (like CAN-SPAM) or platform TOS. Use respectfully and compliantly.
