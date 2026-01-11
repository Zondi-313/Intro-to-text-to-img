import requests
from PIL import Image
from io import BytesIO
from config import API_KEY

API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-3-medium-diffusers"

def generate_image_from_text(prompt: str) -> Image.Image:
    header ={"Authorization": f"Bearer {API_KEY}"}
    payload = {"inputs": prompt}

    try:
        response = requests.post(API_URL, headers=header, json=payload,timeout=30)
        response.raise_for_status()

        if 'image' in response.headers.get('Content-Type', ''):
            image = Image.open(BytesIO(response.content))
            return image
        else:
            raise Exception("The response is not an image, might be an erro message.")
    except requests.exceptions.RequestException as e:
        raise Exception(F"Request error: {e}")
    
def main():
    print("Welcome to the Text-to-Image Generator!")
    print("Type quit to exit the program")

    while True:
        prompt=input("Enter a description for the image you want to generate:\n ").strip()
        if prompt.lower() == "quit":
            print("Thank You For Using Our Program. Goodbye!")
            break
        print("Generating image.......")
        try:
            image = generate_image_from_text(prompt)
            image.show()
            save_option = input("Do you want to save the image? (yes/no): ").strip().lower()
            if save_option == "yes":
                filename = input("Enter image name: ").strip()
                filename="".join(c for c in filename if c.isalnum() or c in (' ', '.', '_')).strip()
                image.save(f"{filename}.png")
                print(f"Image saved as {filename}")
            else:
                print("Image not saved.")
        except Exception as e:
            print(f"An error occurred: {e}")
if __name__ == "__main__":
    main()