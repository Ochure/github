import requests
import argparse

def fetch_github_activity(username):
    url = f"https://api.github.com/users/{username}/events/public"
    
    response = requests.get(url)

    # Handle API rate limits
    if response.status_code == 403:
        print("Error: Rate limit exceeded. Try again later or use authentication.")
        return

    # Handle invalid usernames (404 error)
    if response.status_code == 404:
        print(f"Error: GitHub user '{username}' not found.")
        return

    # Handle other unexpected errors
    if response.status_code != 200:
        print(f"Error: Unable to fetch data (Status Code: {response.status_code})")
        return

    # Parse the response
    events = response.json()
    if not events:
        print(f"No recent activity found for {username}.")
        return

    print(f"Recent GitHub activity for {username}:")
    for event in events[:5]:  # Show the latest 5 events
        event_type = event["type"]
        repo_name = event["repo"]["name"]
        
        # Handle different event types
        if event_type == "PushEvent":
            commits = event["payload"].get("commits", [])
            commit_messages = [commit["message"] for commit in commits]
            print(f"- {event_type} in {repo_name}: {commit_messages}")
        elif event_type == "PullRequestEvent":
            action = event["payload"]["action"]
            print(f"- {event_type} in {repo_name}: PR {action}")
        elif event_type == "IssuesEvent":
            action = event["payload"]["action"]
            print(f"- {event_type} in {repo_name}: Issue {action}")
        else:
            print(f"- {event_type} in {repo_name}")

# Example usage
fetch_github_activity("invalid_username123")  # Replace with any GitHub username

