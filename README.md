# AI Lead Generator: Business Lead Scoring Sketch

A Python sketch of a B2B lead pipeline: discover businesses, read a homepage, score fit for a service from 1 to 10, and export a sorted CSV. The shape is real. The data is not yet.

Write-up with honest limits: https://muhammadrauf.com/ai-lead-generator-business-lead-scoring/

## Honest scope first

This is an educational pipeline sketch, not a working lead generator. Read this before running it for sales.

- Directory discovery is hardcoded. Query, location, and pages inputs are printed and ignored, and four invented Austin plumbing businesses with example addresses are returned for every search. No directory is contacted.
- The real homepage extractor exists but is never called. The entry point reads invented homepage text chosen by URL substring: an SSL error, a built in 1999 line, or a professional booking line.
- A crawled text containing the word Error auto scores 9 out of 10 with a hardcoded urgent need for web services reason, whatever service was offered. Unreachable businesses rank first.
- The export has no contact details: business name, URL, score, and reason only. No email, phone, address, contact page, source, or discovery date. There is no qualification threshold, every row is exported under a qualified filename.
- Model scores are unvalidated for type and range, homepage text is pasted into the prompt unsanitised, and model errors return score 0 sorted with genuine low scores.
- The model client is constructed before the key check, so a clean machine with no key can raise before the no API key branch runs. Model name is hardcoded and old, with no timeout, retry, or cost cap.
- The unused extractor disables certificate verification and silences the warning, returns non 200 status as a short string that reaches the model as copy, and identifies the bot with a placeholder website.
- No robots or terms handling, rate limiting, lawful basis tracking, suppression or opt out handling, retention limits, provenance, deduplication, or existence verification. The disclaimer below is not a substitute for implementing them.
- Requirements are unpinned and the test runner is missing from them. The single test covers a crawler timeout only.
- The export filename is fixed and overwritten every run, with no query, location, or date recorded.

## What is in the code

- Directory scraper: hardcoded mock businesses, query and location ignored.
- Site crawler: real text extractor, currently unwired, plus mock homepage text.
- Lead scorer: model or error based 1 to 10 score with a one sentence reason.
- Entry point: command line query, location, service, sorted CSV export.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Lead-Generator.git
cd AI-Lead-Generator
pip install -r requirements.txt
python -m src.main --query "Plumbers" --location "Austin" --service "Web Design"
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Homepage text leaves your machine in the model prompt when a key is set.

## Testing

One test covers the crawler timeout path. No test covers mock labelling, unreachable scoring, invalid model scores, missing keys, or export shape, and the test runner is missing from requirements.

Directories, business websites, dependencies, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Lawful data source with pagination, deduplication, provenance, and discovery dates. Mock data labelled or removed from the default path.
2. Safe crawler: certificate verification on, honest operator identity, robots and terms respected, rate limits, status and content type checks, contact extraction.
3. Reachable or dropped: email, phone, or contact route required before a record is called a lead, with source per field.
4. Validated scoring: key check first, score schema enforced, untrusted homepage text, unreachable flagged for review instead of auto scored 9.
5. Qualification threshold, corroborating signals, evidence tied reasons, model errors separated from low scores.
6. Compliance layer: lawful basis, suppression, retention, deletion, audit log.
7. Pinned requirements with test runner, timestamped exports, failure exit codes, wider tests.

## Disclaimer

Unsolicited outreach and scraping directories may violate anti spam laws or platform terms. Use respectfully and compliantly, and implement the compliance layer above before real use.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Mock businesses must never be presented as discovered leads, and no record exports without a contact route and provenance.

## License

MIT, see [LICENSE](LICENSE).
