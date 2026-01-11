# Django Ecommerce Project

A complete ecommerce website built with Django featuring product catalog, shopping cart, order management, and user authentication.

## Features

- **Product Management**: Browse products by category, view product details
- **Shopping Cart**: Add/remove products, update quantities
- **Order Processing**: Create orders, view order history
- **User Authentication**: Register, login, logout
- **Admin Panel**: Full admin interface for managing products, orders, and users

## Project Structure

```
ecommerce/
├── ecommerce/          # Main project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── products/           # Product catalog app
│   ├── models.py       # Product and Category models
│   ├── views.py
│   ├── urls.py
│   └── ...
├── cart/               # Shopping cart app
│   ├── models.py       # Cart and CartItem models
│   ├── views.py
│   └── ...
├── orders/             # Order management app
│   ├── models.py       # Order and OrderItem models
│   ├── views.py
│   └── ...
├── accounts/           # User authentication app
│   ├── models.py       # UserProfile model
│   ├── views.py
│   └── ...
├── templates/          # HTML templates
├── static/             # Static files (CSS, JS, images)
├── media/              # User uploaded files
└── manage.py
```

## Installation & Setup

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run Migrations

Create the database tables:

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 3: Create Superuser

Create an admin account to access the Django admin panel:

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin username, email, and password.

### Step 4: Run the Development Server

```bash
python manage.py runserver
```

The site will be available at `http://127.0.0.1:8000/`

## Usage

### Admin Panel

1. Go to `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials
3. Add categories and products through the admin interface

### Adding Products

1. Login to the admin panel
2. Navigate to Products > Categories and add categories
3. Navigate to Products > Products and add products with images, prices, and descriptions

### Shopping Flow

1. Browse products on the homepage
2. Click on a product to view details
3. Add products to cart
4. View cart and update quantities
5. Checkout to create an order
6. View order history (if logged in)

## Apps Overview

### Products App
- **Category**: Product categories with slugs
- **Product**: Products with name, description, price, images, stock

### Cart App
- **Cart**: Shopping cart linked to session
- **CartItem**: Individual items in the cart

### Orders App
- **Order**: Customer orders with shipping information
- **OrderItem**: Individual items in an order

### Accounts App
- **UserProfile**: Extended user profile information
- User authentication (login, register, logout)

## Technologies Used

- Django 5.2
- SQLite (default database)
- Bootstrap 5 (for styling)
- Pillow (for image handling)

## Next Steps

Consider adding:
- Payment integration (Stripe, PayPal)
- Email notifications
- Product reviews and ratings
- Search functionality
- User dashboard
- Product recommendations
- Inventory management
- Shipping integration

## License

This project is for educational purposes.
