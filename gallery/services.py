import requests

BASE_URL = "https://dog.ceo/api"

def extract_breed(url):
    try:
        return url.split("/")[4]
    except:
        return None

def get_random_dog():
    try:
        res = requests.get(f"{BASE_URL}/breeds/image/random", timeout=5)
        res.raise_for_status()

        data = res.json()

        return {
            "image_url": data["message"],
            "breed": extract_breed(data["message"])
        }

    except requests.exceptions.RequestException:
        return {
            "error": "External API failed. Please try again later."
        }

def get_dog_by_breed(breed):
    res = requests.get(f"{BASE_URL}/breed/{breed}/images/random")
    data = res.json()

    return {
        "image_url": data["message"],
        "breed": breed
    }