import requests
import csv

def collect_remoteok_jobs():
    """
    Collect job listings from RemoteOK API with fields:
    Company Name, Job Role, Location, and Tags.
    """
    url = "https://remoteok.com/api"  
    headers = {"User-Agent": "Mozilla/5.0"} 

    try:
        print("Fetching job data from RemoteOK...")
        response = requests.get(url, headers=headers)
        response.raise_for_status()  

        data = response.json()

        
        jobs_data = data[1:]

        job_list = []
        for job in jobs_data:
            job_list.append({
                "Company Name": job.get("company", ""),
                "Job Role": job.get("position", ""),
                "Location": job.get("location", ""),
                "Tags": ", ".join(job.get("tags", []))
            })

        print(f"Successfully collected {len(job_list)} job postings.")
        return job_list

    except requests.exceptions.RequestException as e:
        print(f"Error fetching job data: {e}")
        return []

def save_to_csv(data, filename):
    """
    Save job listings to CSV.
    """
    if not data:
        print(f"No data to save to {filename}.")
        return

    keys = data[0].keys()
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as output_file:
            dict_writer = csv.DictWriter(output_file, fieldnames=keys)
            dict_writer.writeheader()
            dict_writer.writerows(data)

        print(f"Data successfully saved to {filename}")
    except IOError as e:
        print(f"Error saving to CSV: {e}")


if __name__ == "__main__":
    jobs = collect_remoteok_jobs()
    save_to_csv(jobs, "remoteok_jobs.csv")
