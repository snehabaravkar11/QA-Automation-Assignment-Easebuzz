import requests
import json

API_URL = "https://jsonplaceholder.typicode.com/posts"
output_file = "first_5_posts.json"

def fetch_posts():
    response = requests.get(API_URL)
    
    # Validate status code
    if response.status_code != 200:
        raise Exception(f"API request failed with status code: {response.status_code}")
    
    return response.json()

def validate_posts(posts):
    required_keys = {"userId", "id", "title", "body"}
    
    for idx, post in enumerate(posts):
        if not required_keys.issubset(post.keys()):
            raise ValueError(f"Post at index {idx} is missing required keys")
    
    print("✅ All posts contain required keys")

def save_first_5(posts):
    first_5 = posts[:5]
    
    with open(output_file, "w") as f:
        json.dump(first_5, f, indent=4)
    
    print(f"✅ First 5 posts saved to {output_file}")

def main():
    try:
        posts = fetch_posts()
        print(f"✅ Fetched {len(posts)} posts")
        
        validate_posts(posts)
        save_first_5(posts)
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
