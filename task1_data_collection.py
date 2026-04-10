import requests
import time
import json
import os
import datetime

# I created a helper function for the API calls so I don't have to repeat myself.
# This uses the exact error handling structure taught in Lesson 17.
def fetch_from_api(url):
    headers = {"User-Agent": "TrendPulse/1.0"}
    
    try:
        # timeout=10 makes sure we don't wait forever if the server is slow
        response = requests.get(url, headers=headers, timeout=10)
        
        # Check if the request was successful
        if response.status_code == 200:
            return response.json()
        elif response.status_code >= 500:
            # Server error. I am returning None so the script doesn't crash.
            return None
        else:
            return None
            
    except requests.exceptions.Timeout:
        return None
    except requests.exceptions.ConnectionError:
        return None

def main():
    # I set up a dictionary to hold my categories and the keywords to look for.
    categories = {
        "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
        "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
        "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
        "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
        "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
    }

    # Step 1: Get the list of the top 500 story IDs
    print("Fetching top story IDs...")
    top_stories_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    top_ids = fetch_from_api(top_stories_url)
    
    if top_ids == None:
        print("Failed to get stories from HackerNews.")
        return
        
    # The assignment says to fetch the first 500 IDs
    top_ids = top_ids[0:500]

    # I need a list to store the final cleaned-up story dictionaries
    collected_stories = []
    
    # I am creating a 'cache' dictionary. This saves stories I have already downloaded
    # so I don't waste time asking the HackerNews API for the same story twice.
    story_cache = {} 
    
    # I am setting up variables to count how many stories I find in each category
    count_tech = 0
    count_world = 0
    count_sports = 0
    count_science = 0
    count_ent = 0

    # Step 2: Loop through each category to find matching stories
    for category_name, keywords_list in categories.items():
        print(f"Processing category: {category_name}...")
        
        # The instructions say to wait 2 seconds between each category loop
        time.sleep(2) 
        
        for story_id in top_ids:
            
            # If I haven't downloaded this story yet, fetch it from the API
            if story_id not in story_cache:
                item_url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
                story_data = fetch_from_api(item_url)
                
                if story_data != None:
                    story_cache[story_id] = story_data
                else:
                    continue # Skip this ID if the download failed
            
            # Get the story from my cache
            story = story_cache[story_id]
            
            # Make sure it's actually a story and has a title
            if story == None or story.get('type') != 'story' or 'title' not in story:
                continue
                
            # Make the title lowercase so it's easier to match keywords
            title_lower = story['title'].lower()
            
            # Check if any keyword matches the title
            found_match = False
            for keyword in keywords_list:
                if keyword in title_lower:
                    found_match = True
                    break
            
            if found_match == True:
                # I need to make sure I haven't already saved this story in another category
                is_duplicate = False
                for saved_story in collected_stories:
                    if saved_story['post_id'] == story_id:
                        is_duplicate = True
                        break
                
                # If it's a brand new story, extract the 7 required fields
                if is_duplicate == False:
                    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    
                    new_story = {
                        "post_id": story.get("id"),
                        "title": story.get("title"),
                        "category": category_name,
                        "score": story.get("score", 0),
                        "num_comments": story.get("descendants", 0), 
                        "author": story.get("by", "Unknown"),
                        "collected_at": current_time
                    }
                    collected_stories.append(new_story)
                    
                    # Update my counters for the final print statement
                    if category_name == "technology":
                        count_tech += 1
                    elif category_name == "worldnews":
                        count_world += 1
                    elif category_name == "sports":
                        count_sports += 1
                    elif category_name == "science":
                        count_science += 1
                    elif category_name == "entertainment":
                        count_ent += 1

    # Step 3: Save to a JSON File
    # Create the data folder if I don't have it already
    if not os.path.exists("data"):
        os.makedirs("data")

    # Get today's date for the filename (YYYYMMDD)
    today_date = datetime.datetime.now().strftime("%Y%m%d")
    file_name = f"data/trends_{today_date}.json"
    
    # Save the list of dictionaries into the JSON file
    with open(file_name, "w", encoding="utf-8") as json_file:
        json.dump(collected_stories, json_file, indent=4)
        
    # Print the final summary exactly how the screenshot showed it
    print(f"\nCollected {len(collected_stories)} stories. Saved to {file_name}")
    print(f" - technology: {count_tech}")
    print(f" - worldnews: {count_world}")
    print(f" - sports: {count_sports}")
    print(f" - science: {count_science}")
    print(f" - entertainment: {count_ent}")

# This makes sure the main function only runs if I play this script directly
if __name__ == "__main__":
    main()