from PIL import Image, ImageDraw, ImageFont

def create_test_image(output_path="cover.jpg"):
    """Creates a simple test image."""
    try:
        img = Image.new('RGB', (600, 800), color = 'darkgray')
        d = ImageDraw.Draw(img)

        # Use a default font
        try:
            font = ImageFont.truetype("arial.ttf", 40)
        except IOError:
            font = ImageFont.load_default()

        d.text((150, 350), "My Ebook Cover", fill=(255, 255, 255), font=font)
        img.save(output_path)
        print(f"Test image saved as {output_path}")
    except Exception as e:
        print(f"Could not create test image: {e}")
        # Create a dummy file if Pillow fails for any reason
        with open(output_path, 'w') as f:
            f.write("dummy image")

if __name__ == '__main__':
    create_test_image()
