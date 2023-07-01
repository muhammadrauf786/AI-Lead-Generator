import pandas as pd
import argparse
from src.directory_scraper import DirectoryScraper
from src.site_crawler import SiteCrawler
from src.lead_scorer import LeadScorer

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", type=str, default="Plumbers")
    parser.add_argument("--location", type=str, default="Austin")
    parser.add_argument("--service", type=str, default="Web Design")
    args = parser.parse_args()

    scraper = DirectoryScraper(args.query, args.location)
    leads = scraper.scrape_leads()
    
    if not leads:
        print("No business found.")
        return
        
    crawler = SiteCrawler()
    scorer = LeadScorer(service_offered=args.service)
    
    scored_leads = []
    
    for lead in leads:
        content = crawler.crawl_mock(lead['url'])
        
        evaluation = scorer.score_lead(lead['name'], content)
        
        scored_leads.append({
            "Business Name": lead['name'],
            "URL": lead['url'],
            "Lead Score": evaluation['score'],
            "Reason": evaluation['reason']
        })
        
    df = pd.DataFrame(scored_leads)
    df = df.sort_values(by="Lead Score", ascending=False)
    
    output_file = "qualified_leads.csv"
    df.to_csv(output_file, index=False)
    
    print("\n--- Qualified Leads Report ---")
    print(df.to_string())
    print(f"\nSaved to {output_file}")

if __name__ == "__main__":
    main()
