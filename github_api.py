import requests
import datetime

def check_github_status(username):
    """
    Check if a user has contributed today by scraping their public profile.
    Slower than API but requires no token.
    """
    if not username:
        return None
    
    url = f"https://github.com/users/{username}/contributions"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            # Check for today's date in the SVG response
            today = datetime.date.today().isoformat()
            if f'data-date="{today}"' in response.text:
                # Basic string search for "data-count" or similar indicators
                # In modern GitHub, it's often 'data-level="1"' or higher
                if f'data-date="{today}"' in response.text and ('data-level="1"' in response.text or 'data-level="2"' in response.text or 'data-level="3"' in response.text or 'data-level="4"' in response.text):
                    return True
            return False
    except:
        pass
    return None
