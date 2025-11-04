#!/usr/bin/env python3

#Image Fetcher - A practical tool for downloading images from the web
#Demonstrates Ubuntu Principles: Community, Respect, Sharing, Practicality


import os
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path

def create_directory(directory_name="Fetched_Images"):
    """
    Create directory for storing images if it doesn't exist
    Implements Sharing principle by organizing images for later use
    """
    try:
        os.makedirs(directory_name, exist_ok=True)
        print(f"✓ Directory '{directory_name}' is ready")
        return directory_name
    except PermissionError:
        print("❌ Error: Permission denied when creating directory")
        return None
    except Exception as e:
        print(f"❌ Error creating directory: {e}")
        return None

def extract_filename_from_url(url):
    """
    Extract filename from URL or generate a meaningful one
    Demonstrates Practicality through smart filename handling
    """
    try:
        # Parse the URL and extract the path
        parsed_url = urlparse(url)
        path = unquote(parsed_url.path)
        
        # Extract filename from path
        filename = os.path.basename(path)
        
        # If no proper filename exists, generate one
        if not filename or '.' not in filename:
            # Use domain name and generate a unique filename
            domain = parsed_url.netloc.replace('www.', '').split('.')[0]
            filename = f"{domain}_image_{hash(url) % 10000:04d}.jpg"
        else:
            # Ensure the filename has a proper extension
            name, ext = os.path.splitext(filename)
            if not ext:
                filename = f"{name}.jpg"
        
        return filename
    except Exception as e:
        print(f"⚠️  Could not extract filename, using default: {e}")
        return f"downloaded_image_{hash(url) % 10000:04d}.jpg"

def download_image(url, directory):
    """
    Download image from URL with proper error handling
    Embodies Respect through graceful error handling
    Connects to Community through web interaction
    """
    try:
        # Set a reasonable timeout and user-agent header
        headers = {
            'User-Agent': 'ImageFetcher/1.0 (Ubuntu Principles Tool)'
        }
        
        print(f"🔄 Connecting to {urlparse(url).netloc}...")
        response = requests.get(url, headers=headers, timeout=30, stream=True)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Check if content is actually an image
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            print("❌ Error: The URL does not point to an image file")
            return False
        
        # Extract and prepare filename
        filename = extract_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        # Save the image in binary mode
        print(f"💾 Saving image as '{filename}'...")
        with open(filepath, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        
        # Verify the file was saved
        if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
            file_size = os.path.getsize(filepath) / 1024  # Size in KB
            print(f"✅ Success! Image saved: {filepath} ({file_size:.1f} KB)")
            return True
        else:
            print("❌ Error: File was not saved properly")
            return False
            
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Unable to reach the server")
    except requests.exceptions.Timeout:
        print("❌ Timeout Error: Connection took too long")
    except requests.exceptions.RequestException as e:
        print(f"❌ Request Error: {e}")
    except IOError as e:
        print(f"❌ File Error: Unable to save image - {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
    
    return False

def main():
    """
    Main function that orchestrates the image fetching process
    Demonstrates Practicality by solving a real-world need
    """
    print("=" * 50)
    print("🖼️  Image Fetcher - Ubuntu Principles in Action")
    print("=" * 50)
    print("Community: Connecting to the wider web")
    print("Respect: Graceful error handling")
    print("Sharing: Organized image storage")
    print("Practicality: Solving real needs")
    print("=" * 50)
    
    # Create directory for sharing and organization
    directory = create_directory()
    if not directory:
        return
    
    while True:
        print("\n🌐 Enter an image URL (or 'quit' to exit):")
        url = input("URL: ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("👋 Thank you for using Image Fetcher!")
            break
        
        if not url:
            print("⚠️  Please enter a valid URL")
            continue
        
        # Validate URL format
        if not url.startswith(('http://', 'https://')):
            print("⚠️  Please include http:// or https:// in the URL")
            continue
        
        # Download the image
        success = download_image(url, directory)
        
        if success:
            print("🎉 Image fetched successfully!")
        else:
            print("😞 Failed to download the image")
        
        print("\n" + "-" * 50)

if __name__ == "__main__":
    # Check if requests library is available
    try:
        import requests
    except ImportError:
        print("❌ Error: The 'requests' library is required.")
        print("Install it using: pip install requests")
        exit(1)
    
    main()