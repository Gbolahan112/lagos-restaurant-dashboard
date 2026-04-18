
from apify_client import ApifyClient

apify_client = ApifyClient("<YOUR_API_TOKEN>")

# Define the input for the Actor
actor_input = {
    "searchStringsArray": ["ramen"],
    "locationQuery": "New York, USA",
    "maxCrawledPlacesPerSearch": 10,
    "language": "en",
}

# Run an Actor with an input
print("Running the Actor...")
actor_run = apify_client.actor('compass/crawler-google-places').start(run_input=actor_input)

print("🚀 Actor was started")
print("💾 Check your run here: https://console.apify.com/actors/runs/%(id)s" % {"id": actor_run["id"]})