from PIL import Image, ImageDraw, ImageFont
import os

# Create directory if it doesn't exist
os.makedirs("static/images", exist_ok=True)

def create_placeholder_image(width, height, filename, text, bg_color=(210, 180, 140), text_color=(40, 40, 40)):
    """Create a placeholder image with specified dimensions, filename and text"""
    image = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(image)
    
    # Try to use a default font, fallback to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except IOError:
        font = ImageFont.load_default()
    
    # Get text size for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Calculate position for centered text
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    draw.text((x, y), text, fill=text_color, font=font)
    
    # Save the image
    image.save(f"static/images/{filename}")
    print(f"Created placeholder image: {filename}")

# Generate placeholder images for all required files

# Hero background (1920x800)
create_placeholder_image(1920, 800, "hero-kitchen-furniture.jpg", "Hero Kitchen Furniture", (220, 200, 180))

# Catalog background (1920x600)
create_placeholder_image(1920, 600, "catalog-bg.jpg", "Catalog Background", (200, 190, 170))

# Contact background (1920x600)
create_placeholder_image(1920, 600, "contact-furniture.jpg", "Contact Furniture", (210, 195, 175))

# About section background
create_placeholder_image(800, 600, "wood-bg.jpg", "Wood Texture", (190, 170, 150))

# Kitchen furniture for about section
create_placeholder_image(800, 600, "kitchen-furniture.jpg", "Kitchen Furniture", (200, 180, 160))

# Catalog images (600x400)
create_placeholder_image(600, 400, "kitchen1.jpg", "Kitchen Scandinavia", (215, 195, 175))
create_placeholder_image(600, 400, "kitchen2.jpg", "Kitchen Laguna", (225, 205, 185))
create_placeholder_image(600, 400, "kitchen3.jpg", "Kitchen Modern", (235, 215, 195))

create_placeholder_image(600, 400, "hallway1.jpg", "Hallway Vesta", (210, 190, 170))
create_placeholder_image(600, 400, "hallway2.jpg", "Hallway Elegant", (220, 200, 180))
create_placeholder_image(600, 400, "hallway3.jpg", "Hallway Optima", (230, 210, 190))

create_placeholder_image(600, 400, "living1.jpg", "Living Comfort", (215, 195, 175))
create_placeholder_image(600, 400, "bedroom1.jpg", "Bedroom Relax", (225, 205, 185))
create_placeholder_image(600, 400, "living2.jpg", "Living Premium", (235, 215, 195))

print("\nPlaceholder images have been created in static/images/")
print("To use real images:")
print("1. Download high-quality furniture images from stock photo sites")
print("2. Replace the placeholder images with real photos maintaining the same filenames")
print("3. Ensure images match the required dimensions for best display")