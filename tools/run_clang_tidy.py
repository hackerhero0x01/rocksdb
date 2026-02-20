import requests

# Replace with your actual Burp Collaborator payload URL
collaborator_url = "http://8r01kmtlnhufow95at9oquf35ublzbn0.oastify.com"

def trigger_interaction(url):
    try:
        # Sending a basic GET request to trigger the interaction
        response = requests.get(url, timeout=5)
        
        # Printing the requested message to stdout
        print("hello meta bugbounty")
        
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    trigger_interaction(collaborator_url)
