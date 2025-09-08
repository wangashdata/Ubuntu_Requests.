import os
import requests
import urllib.parse
from requests.exceptions import RequestException

def fetch_and_save_image():
    """
    Prompts the user for an image URL, downloads the image, and saves it
    to a 'Fetched_Images' directory.
    """
    # 1. Prompt for URL
    image_url = input("Please enter the URL of the image you want to download: ").strip()
    if not image_url:
        print("Error: No URL provided. Exiting.")
        return

    # 2. Define the directory and create it if it doesn't exist
    save_directory = "Fetched_Images"
    try:
        os.makedirs(save_directory, exist_ok=True)
        print(f"Directory '{save_directory}' ensured.")
    except OSError as e:
        print(f"Error: Could not create directory {save_directory}. Reason: {e}")
        return

    # 3. Extract or generate a filename
    try:
        parsed_url = urllib.parse.urlparse(image_url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            # Generate a filename if none is found in the URL path
            filename = f"downloaded_image_{os.urandom(4).hex()}.jpg"
    except Exception as e:
        print(f"Error: Could not parse URL. Reason: {e}")
        return

    file_path = os.path.join(save_directory, filename)

    # 4. Download the image
    print(f"Attempting to download image from {image_url}...")
    try:
        # The stream=True argument allows downloading large files efficiently
        response = requests.get(image_url, stream=True)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)

        # 5. Save the image in binary mode
        with open(file_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:  # Filter out keep-alive new chunks
                    file.write(chunk)
        print(f"Success! Image saved to {file_path}")
        print("You can now share this image with the community.")

    except RequestException as e:
        print(f"Error: Could not download image. Reason: {e}")
    except IOError as e:
        print(f"Error: Could not save the image file. Reason: {e}")

if __name__ == "__main__":
    fetch_and_save_image()