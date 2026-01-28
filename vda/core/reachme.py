from PIL import Image
import io

def process_image(image_data):
    # This function uses a vulnerable version of Pillow
    # CVE-2020-10177: Improper handling of floating-point numbers
    try:
        # Open the image from binary data
        img = Image.open(io.BytesIO(image_data))
        
        # Attempt to create a thumbnail, which can trigger the vulnerability
        img.thumbnail((100, 100))
        
        # Save the processed image to a buffer
        buffer = io.BytesIO()
        img.save(buffer, format="PNG")
        return buffer.getvalue()
    except Exception as e:
        print(f"Error processing image: {str(e)}")
        return None

# Example usage
if __name__ == "__main__":
    # This is just a placeholder. In a real scenario, you'd get image data from user input
    with open("example.png", "rb") as f:
        image_data = f.read()
    
    processed_image = process_image(image_data)
    if processed_image:
        print("Image processed successfully")
    else:
        print("Image processing failed")
