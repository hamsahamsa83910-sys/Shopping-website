import os
import django
import urllib.request
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image, ImageDraw

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')
django.setup()

from store.models import Category, Product
from django.contrib.auth.models import User

def create_mock_image(title, bg_color, accent_color):
    """Draw a premium-looking geometric digital product card placeholder image using Pillow."""
    img = Image.new('RGB', (600, 600), color=bg_color)
    draw = ImageDraw.Draw(img)
    
    # Draw geometric background rings
    for r in range(120, 240, 20):
        draw.ellipse([300 - r, 300 - r, 300 + r, 300 + r], outline=accent_color, width=1)
        
    # Draw solid center disc
    draw.ellipse([300 - 80, 300 - 80, 300 + 80, 300 + 80], fill='#0f0c1b', outline=accent_color, width=2)
    
    draw.line([300, 50, 300, 550], fill=accent_color, width=1)
    draw.line([50, 300, 550, 300], fill=accent_color, width=1)
    draw.rectangle([10, 10, 590, 590], outline=accent_color, width=2)
    
    byte_arr = BytesIO()
    img.save(byte_arr, format='JPEG')
    byte_arr.seek(0)
    
    return ContentFile(byte_arr.read(), name=f"{title.lower().replace(' ', '_')}.jpg")

def download_image(url):
    """Download an image from a URL, returning a ContentFile or None if failed."""
    try:
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.0.0 Safari/537.36'}
        )
        # 8 second timeout
        with urllib.request.urlopen(req, timeout=8) as response:
            return ContentFile(response.read())
    except Exception as e:
        print(f"   [!] Failed to download image from {url}: {e}")
        return None

def seed():
    print("Purging database state...")
    Product.objects.all().delete()
    Category.objects.all().delete()
    User.objects.filter(username__in=['admin', 'customer']).delete()
    
    print("Creating categories...")
    grocery = Category.objects.create(name="Grocery")
    snacks = Category.objects.create(name="Snacks & Drinks")
    beauty = Category.objects.create(name="Beauty & Care")
    household = Category.objects.create(name="Household & Lifestyle")
    electronics = Category.objects.create(name="Mobiles & Electronics")
    
    products_data = [
        # --- Grocery Category ---
        {
            "category": grocery,
            "name": "Fresh Organic Gala Apples (1kg)",
            "description": "Sweet, crisp, and freshly picked organic gala apples. Perfect for healthy snacking, baking, or fresh juice.",
            "price": 5.99,
            "discount_price": 4.49,
            "stock": 40,
            "bg": "#0a1308",
            "accent": "#00e676",
            "url": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": grocery,
            "name": "Fresh Organic Spinach Bundle",
            "description": "Vibrant and nutrient-rich organic spinach leaves, washed and ready to serve. Great for salads, smoothies, or sautéing.",
            "price": 3.49,
            "discount_price": None,
            "stock": 25,
            "bg": "#0a1308",
            "accent": "#00e676",
            "url": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": grocery,
            "name": "Ripe Hass Avocados Pack (4 count)",
            "description": "Creamy and delicious Hass avocados, pre-selected for perfect ripeness. Excellent source of healthy fats for toast and guacamole.",
            "price": 8.99,
            "discount_price": 6.99,
            "stock": 30,
            "bg": "#0e1c0c",
            "accent": "#00e676",
            "url": "https://images.unsplash.com/photo-1523049673857-eb18f1d7b578?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": grocery,
            "name": "Fresh Organic Bananas Bundle",
            "description": "A sweet bundle of fresh organic yellow bananas. High in potassium and perfect for quick energy boosts.",
            "price": 2.99,
            "discount_price": 1.99,
            "stock": 50,
            "bg": "#0a1308",
            "accent": "#ffb300",
            "url": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=600&auto=format&fit=crop&q=60"
        },

        # --- Snacks & Drinks Category ---
        {
            "category": snacks,
            "name": "Gourmet Kettle Potato Chips (Salted)",
            "description": "Extra crunchy, kettle-cooked potato chips seasoned with fine sea salt. Made from locally sourced potatoes.",
            "price": 4.99,
            "discount_price": 3.99,
            "stock": 60,
            "bg": "#1c100c",
            "accent": "#ffb300",
            "url": "https://images.unsplash.com/photo-1566478989037-eec170784d0b?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": snacks,
            "name": "Organic Green Tea Matcha Drink",
            "description": "Refreshing unsweetened iced green tea brewed with ceremonial-grade matcha leaves. Energizes naturally with zero calories.",
            "price": 3.29,
            "discount_price": None,
            "stock": 80,
            "bg": "#0c1813",
            "accent": "#00e676",
            "url": "https://images.unsplash.com/photo-1536256263959-770b48d82b0a?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": snacks,
            "name": "Dark Chocolate Sea Salt Bars (3 pack)",
            "description": "Luxurious 72% single-origin dark chocolate blended with flakes of sea salt. Organic and fair-trade certified.",
            "price": 6.50,
            "discount_price": 5.20,
            "stock": 45,
            "bg": "#150b07",
            "accent": "#ffb300",
            "url": "https://images.unsplash.com/photo-1515003197210-e0cd71810b5f?w=600&auto=format&fit=crop&q=60"
        },

        # --- Beauty & Care Category ---
        {
            "category": beauty,
            "name": "Hydrating Hyaluronic Facial Cleanser",
            "description": "Gentle daily foaming cleanser infused with pure hyaluronic acid. Cleanses deeply while retaining skin moisture.",
            "price": 18.00,
            "discount_price": 14.40,
            "stock": 35,
            "bg": "#120815",
            "accent": "#00f2fe",
            "url": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": beauty,
            "name": "Ultra-Soothe Daily Moisturizer",
            "description": "Lightweight, non-greasy moisturizing cream fortified with ceramides and calming aloe vera. Suitable for sensitive skin types.",
            "price": 24.00,
            "discount_price": None,
            "stock": 20,
            "bg": "#120815",
            "accent": "#8a2be2",
            "url": "https://images.unsplash.com/photo-1608248597279-f99d160bfcbc?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": beauty,
            "name": "Organic Shea Butter Body Balm",
            "description": "Deeply nourishing body butter extracted from premium African shea nuts. Enriched with vitamin E to heal dry skin.",
            "price": 15.50,
            "discount_price": 12.00,
            "stock": 40,
            "bg": "#150c08",
            "accent": "#ffb300",
            "url": "https://images.unsplash.com/photo-1601049541289-9b1b7bbbfe19?w=600&auto=format&fit=crop&q=60"
        },

        # --- Household & Lifestyle Category ---
        {
            "category": household,
            "name": "Ultrasonic Essential Oil Diffuser",
            "description": "Sleek ceramic diffuser with mist settings and ambient LED lighting glow. Humidifies your room with aromatherapy fragrance.",
            "price": 39.99,
            "discount_price": 29.99,
            "stock": 15,
            "bg": "#080c15",
            "accent": "#8a2be2",
            "url": "https://images.unsplash.com/photo-1608571423902-eed4a5ad8108?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": household,
            "name": "Eco-Friendly Bamboo Sheet Set",
            "description": "Silky-smooth, breathable double-size sheet set woven from 100% organic bamboo fiber. Hypoallergenic and cool-sleeping.",
            "price": 89.99,
            "discount_price": 74.99,
            "stock": 12,
            "bg": "#0c1508",
            "accent": "#00e676",
            "url": "https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": household,
            "name": "Reusable Double-Wall Travel Coffee Mug",
            "description": "Insulated stainless steel travel tumbler that keeps beverages hot for 12 hours or cold for 24. Leak-proof lock cap.",
            "price": 19.99,
            "discount_price": None,
            "stock": 30,
            "bg": "#0f131a",
            "accent": "#00f2fe",
            "url": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=600&auto=format&fit=crop&q=60"
        },

        # --- Mobiles & Electronics Category ---
        {
            "category": electronics,
            "name": "Aether Holo Smart Phone",
            "description": "Next-generation smartphone with a transparent OLED display, 200MP camera grid, and powered by custom AI neural processors.",
            "price": 899.99,
            "discount_price": 799.99,
            "stock": 10,
            "bg": "#0c081a",
            "accent": "#00f2fe",
            "url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": electronics,
            "name": "Quantum X1 Premium Laptop",
            "description": "Ultra-thin high-performance computing beast with a sleek glass body, vibrant OLED display, and next-generation neural processing chips.",
            "price": 1499.99,
            "discount_price": 1399.99,
            "stock": 8,
            "bg": "#0c081a",
            "accent": "#00f2fe",
            "url": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": electronics,
            "name": "Spectre ANC Wireless Headphones",
            "description": "Premium noise-cancelling wireless audio gear featuring spatial surround sound, memory-foam cushions, and dual active-ambient filters.",
            "price": 299.99,
            "discount_price": 249.99,
            "stock": 15,
            "bg": "#120e24",
            "accent": "#8a2be2",
            "url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=60"
        },
        {
            "category": electronics,
            "name": "Apex Smart Watch Series 5",
            "description": "A futuristic smartwatch with curved display, biometric cardiac monitors, blood-oxygen trackers, and 14-day quantum battery.",
            "price": 199.99,
            "discount_price": 169.99,
            "stock": 18,
            "bg": "#0c081a",
            "accent": "#8a2be2",
            "url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600&auto=format&fit=crop&q=60"
        }
    ]
    
    print("Creating products with real images (with fallback)...")
    for idx, p in enumerate(products_data):
        prod = Product(
            category=p["category"],
            name=p["name"],
            description=p["description"],
            price=p["price"],
            discount_price=p["discount_price"],
            stock=p["stock"]
        )
        
        # Download image from Unsplash
        img_content = download_image(p["url"])
        
        # Clean filename
        safe_name = p["name"].lower().replace(' ', '_').replace('(', '').replace(')', '').replace('/', '').replace(',', '')
        filename = f"{safe_name}.jpg"
        
        if img_content:
            prod.image.save(filename, img_content, save=True)
            print(f" - Created {prod.name} with real photo")
        else:
            # Fallback to Pillow Vector Card
            mock_img = create_mock_image(p["name"], p["bg"], p["accent"])
            prod.image.save(filename, mock_img, save=True)
            print(f" - Created {prod.name} with Pillow vector fallback")

    print("Creating test users...")
    customer = User.objects.create_user(username="customer", email="customer@example.com", password="pass1234")
    customer.first_name = "Jane"
    customer.last_name = "Doe"
    customer.save()
    print(" - Created Customer user: [customer / pass1234]")
    
    admin = User.objects.create_superuser(username="admin", email="admin@example.com", password="admin1234")
    admin.first_name = "Alex"
    admin.last_name = "Smith"
    admin.save()
    print(" - Created Admin superuser: [admin / admin1234]")
    
    print("\nDatabase seeded successfully!")

if __name__ == '__main__':
    seed()
