"""
Run this once after the server has started (so tables exist):
    python seed.py

Populates sample categories and products so the storefront isn't empty.
"""
from app.database import SessionLocal
from app import models
from app.routers.categories import slugify as slugify_cat
from app.routers.products import slugify as slugify_prod

SAMPLE_CATEGORIES = [
    ("Electronics", "📱"),
    ("Fashion", "👗"),
    ("Home & Kitchen", "🏠"),
    ("Beauty", "💄"),
    ("Groceries", "🛒"),
]

SAMPLE_PRODUCTS = [
    # (title, category, orig_price, disc_price, img, featured, flash, new, bestseller)
    ("Wireless Bluetooth Earbuds", "Electronics", 4999, 2499, "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=500", True, True, False, True),
    ("Smart Watch Fitness Tracker", "Electronics", 7999, 4999, "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500", True, False, True, False),
    ("Men's Casual Shirt", "Fashion", 2499, 1299, "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=500", False, True, False, True),
    ("Women's Handbag", "Fashion", 3999, 1999, "https://images.unsplash.com/photo-1591561954557-26941169b49e?w=500", True, False, False, False),
    ("Non-Stick Cookware Set", "Home & Kitchen", 6999, 3999, "https://images.unsplash.com/photo-1584990347449-a5d9f800a783?w=500", False, False, True, True),
    ("Scented Candle Gift Set", "Home & Kitchen", 1999, 999, "https://images.unsplash.com/photo-1602874801007-bd458bb1b8b6?w=500", False, True, False, False),
    ("Organic Face Serum", "Beauty", 2999, 1599, "https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=500", True, False, True, False),
    ("Matte Lipstick Set", "Beauty", 1499, 799, "https://images.unsplash.com/photo-1586495777744-4413f21062fa?w=500", False, True, False, True),
    ("Basmati Rice 5kg", "Groceries", 1799, 1399, "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=500", False, False, False, True),
    ("Cooking Oil 3L", "Groceries", 1299, 999, "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?w=500", False, False, True, False),
]


def run():
    db = SessionLocal()
    try:
        cat_map = {}
        for name, icon in SAMPLE_CATEGORIES:
            slug = slugify_cat(name)
            existing = db.query(models.Category).filter(models.Category.slug == slug).first()
            if not existing:
                existing = models.Category(name=name, icon=icon, slug=slug)
                db.add(existing)
                db.flush()
            cat_map[name] = existing.id
        db.commit()

        for title, cat_name, orig, disc, img, featured, flash, new, bestseller in SAMPLE_PRODUCTS:
            slug = slugify_prod(title)
            if db.query(models.Product).filter(models.Product.slug == slug).first():
                continue
            db.add(models.Product(
                title=title, slug=slug, category_id=cat_map[cat_name],
                orig_price=orig, disc_price=disc, img=img,
                description=f"High quality {title.lower()} at an unbeatable price.",
                rating=4.5, reviews_count=120, stock_qty=80,
                is_featured=featured, is_flash=flash, is_new=new, is_bestseller=bestseller,
            ))
        db.commit()
        print("Seed data inserted successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    run()
