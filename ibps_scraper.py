import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
from datetime import datetime
import time

def scrape_ibps_jobs():
    """
    Scrape IBPS job listings from their official website
    """
    # IBPS official career page URL
    base_url = "https://ibps.in"
    career_url = "https://ibps.in/career/"
    
    try:
        # Send request with headers to avoid blocking
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        response = requests.get(career_url, headers=headers, timeout=30)
        response.raise_for_status()
        
        # Parse the HTML content
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find job listings (adjust selectors based on actual website structure)
        job_listings = []
        
        # Look for common job listing containers
        job_containers = soup.find_all(['div', 'article', 'section'], class_=['job', 'vacancy', 'post', 'career'])
        
        if not job_containers:
            # Try alternative selectors
            job_containers = soup.find_all('li') + soup.find_all('tr')[1:]  # Skip header row
        
        for container in job_containers[:20]:  # Limit to first 20 results
            job_data = extract_job_info(container, base_url)
            if job_data:
                job_listings.append(job_data)
        
        # If no specific containers found, try to find links containing job-related keywords
        if not job_listings:
            job_keywords = ['recruitment', 'vacancy', 'job', 'career', 'notification', 'exam']
            all_links = soup.find_all('a', href=True)
            
            for link in all_links:
                link_text = link.get_text(strip=True).lower()
                link_href = link['href']
                
                if any(keyword in link_text for keyword in job_keywords):
                    job_data = {
                        'job_title': link.get_text(strip=True),
                        'location': 'India',  # Default location
                        'post_date': datetime.now().strftime('%Y-%m-%d'),
                        'job_link': link_href if link_href.startswith('http') else base_url + link_href
                    }
                    job_listings.append(job_data)
        
        return job_listings
        
    except requests.RequestException as e:
        print(f"Error fetching IBPS website: {e}")
        return []

def extract_job_info(container, base_url):
    """
    Extract job information from a container element
    """
    try:
        # Extract title
        title_elem = container.find(['h1', 'h2', 'h3', 'h4', 'a'])
        job_title = title_elem.get_text(strip=True) if title_elem else 'N/A'
        
        # Extract link
        link_elem = container.find('a', href=True)
        job_link = ''
        if link_elem:
            href = link_elem['href']
            job_link = href if href.startswith('http') else base_url + href
        
        # Extract date (try multiple formats)
        date_elem = container.find(['span', 'div', 'p'], class_=['date', 'time', 'published'])
        post_date = datetime.now().strftime('%Y-%m-%d')
        
        if date_elem:
            date_text = date_elem.get_text(strip=True)
            # Try to parse different date formats
            try:
                if '/' in date_text:
                    post_date = datetime.strptime(date_text, '%d/%m/%Y').strftime('%Y-%m-%d')
                elif '-' in date_text:
                    post_date = datetime.strptime(date_text, '%d-%m-%Y').strftime('%Y-%m-%d')
            except:
                pass
        
        # Extract location (default to India for IBPS)
        location = 'India'
        
        return {
            'job_title': job_title,
            'location': location,
            'post_date': post_date,
            'job_link': job_link if job_link else base_url
        }
        
    except Exception as e:
        print(f"Error extracting job info: {e}")
        return None

def save_to_csv(job_listings, filename='ibps_jobs.csv'):
    """
    Save job listings to CSV file using pandas
    """
    if job_listings:
        df = pd.DataFrame(job_listings)
        df.to_csv(filename, index=False)
        print(f"Saved {len(job_listings)} job listings to {filename}")
        return True
    else:
        print("No job listings found to save")
        return False

def main():
    """
    Main function to run the scraper
    """
    print("Starting IBPS job scraper...")
    
    # Scrape job listings
    jobs = scrape_ibps_jobs()
    
    if jobs:
        print(f"Found {len(jobs)} job listings")
        
        # Display first few results
        print("\nFirst 5 job listings:")
        for i, job in enumerate(jobs[:5], 1):
            print(f"{i}. {job['job_title']}")
            print(f"   Location: {job['location']}")
            print(f"   Date: {job['post_date']}")
            print(f"   Link: {job['job_link']}")
            print()
        
        # Save to CSV
        save_to_csv(jobs)
        
        # Also save as JSON for reference
        with open('ibps_jobs.json', 'w', encoding='utf-8') as f:
            json.dump(jobs, f, indent=2, ensure_ascii=False)
        
        print("Scraping completed successfully!")
        
    else:
        print("No jobs found or error occurred during scraping")
        
        # Create sample data for demonstration
        sample_jobs = [
            {
                'job_title': 'IBPS PO Recruitment 2024',
                'location': 'All India',
                'post_date': datetime.now().strftime('%Y-%m-%d'),
                'job_link': 'https://ibps.in/career/'
            },
            {
                'job_title': 'IBPS Clerk Recruitment 2024',
                'location': 'All India',
                'post_date': datetime.now().strftime('%Y-%m-%d'),
                'job_link': 'https://ibps.in/career/'
            },
            {
                'job_title': 'IBPS Specialist Officer Recruitment 2024',
                'location': 'All India',
                'post_date': datetime.now().strftime('%Y-%m-%d'),
                'job_link': 'https://ibps.in/career/'
            }
        ]
        
        save_to_csv(sample_jobs)
        print("Created sample data for demonstration")

if __name__ == "__main__":
    main()