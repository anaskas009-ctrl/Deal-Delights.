# Deal Delights — Backend (FastAPI + PostgreSQL)

Ye backend aapki `deal-delights-homepage.html` storefront ke liye bana hai. Isme
Auth, Products, Categories, Cart, Wishlist, Orders/Checkout, aur ek server-rendered
Admin Panel shamil hai.

## 1. Setup

```bash
cd deal-delights-backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

PostgreSQL mein database bana lein:
```sql
CREATE DATABASE deal_delights;
```

`.env.example` ko copy karke `.env` banayein aur apni DB details daal dein:
```bash
cp .env.example .env
```

## 2. Run

```bash
uvicorn app.main:app --reload
```

- API docs: **http://localhost:8000/docs**
- Admin Panel: **http://localhost:8000/admin**
  - Default login: `admin@dealdelights.pk` / `Admin@12345` (`.env` mein change kar sakte hain)

Pehli baar run hone par tables khud ban jayenge aur admin account bhi khud create ho jayega.

## 3. Sample Data (optional)

```bash
python seed.py
```

Isse 5 categories aur 10 sample products database mein daal dega, taake homepage khali na dikhe.

## 4. Main API Endpoints

| Feature | Method | Endpoint |
|---|---|---|
| Signup | POST | `/api/auth/signup` |
| Login | POST | `/api/auth/login` |
| Current user | GET | `/api/auth/me` (Bearer token) |
| Categories | GET | `/api/categories` |
| Products (filter/search/sort) | GET | `/api/products?category=...&search=...&sort=...` |
| Product detail | GET | `/api/products/{id_or_slug}` |
| View cart | GET | `/api/cart` (Bearer token) |
| Add to cart | POST | `/api/cart/add` |
| Update cart qty | PUT | `/api/cart/{item_id}` |
| Remove cart item | DELETE | `/api/cart/{item_id}` |
| Wishlist | GET/POST/DELETE | `/api/wishlist` |
| Checkout | POST | `/api/orders/checkout` |
| My orders | GET | `/api/orders` |
| Admin: products/categories/orders/users | various | `/api/admin/...` (admin token required) |

## 5. Frontend Connect Karna

Apni `deal-delights-homepage.html` ke JS mein jahan pe dummy/hardcoded arrays hain
(products, categories), wahan `fetch("http://localhost:8000/api/products")` jaisi
calls laga dein. Login ke baad mile `access_token` ko `localStorage` mein rakh kar
har protected request ke `Authorization: Bearer <token>` header mein bhejein.

## 6. Security Notes

- Passwords bcrypt se hash hote hain.
- JWT tokens `SECRET_KEY` se sign hote hain — production mein zaroor strong random
  key set karein.
- Order checkout hamesha server-side price/stock verify karta hai — client se aane
  wali price kabhi trust nahi hoti.
- Production mein `Base.metadata.create_all` ki jagah **Alembic migrations** use
  karein (yeh already dependencies mein shamil hai).
