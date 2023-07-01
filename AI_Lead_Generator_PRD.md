# Product Requirements Document (PRD)

**Project Title:** AI Lead Generator
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** B2B Sales, Freelancers.

## 1. Executive Summary & Objective
Finding quality leads is tedious. The "AI Lead Generator" scrapes business directories (like YellowPages or local Google Maps data if using an API) for a specific query (e.g., "Plumbers in Austin"). It visits each company's website, scrapes their homepage, and uses AI to determine if they need your service (e.g., "Website is outdated, needs a redesign").

## 2. Core Features & Capabilities
- **URL Discovery:** Scrapes a directory to compile a list of business URLs.
- **Homepage Crawling:** Visits each URL and extracts the core textual content.
- **Need Assessment:** The LLM analyzes the text to determine the business's niche and scores their likelihood of needing the user's specific B2B service, exporting the qualified leads to a CSV.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Multi-stage web crawling.
- **Dependencies:** `beautifulsoup4`, `requests`, `pandas`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
AI_Lead_Generator/
├── AI_Lead_Generator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── directory_scraper.py
│   ├── site_crawler.py
│   └── lead_scorer.py
└── tests/
    ├── __init__.py
    └── test_leads.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Sales Automation" style. Includes a "White-Hat Educational Disclaimer".
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init AI Lead Generator project`.
  - **Commit 2:** Message: `Add directory scraper for URL discovery`.
  - **Commit 3:** Message: `Add site crawler and LLM qualification scoring`.

## 5. Security & Edge Cases
- **Malformed URLs & Timeouts:** Many small business websites have broken SSL certificates or take 30 seconds to load. The `requests.get` call MUST have a strict `timeout=5` and ignore SSL errors (`verify=False`) to prevent the entire batch script from hanging indefinitely on a bad lead.
