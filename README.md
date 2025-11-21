# Car Rental Django Application

A lightweight Django car rental application that displays cars from JSON data and handles rental inquiries via email.

## Features

- Car listing and detail pages
- Contact form with rental date selection
- Email notifications via Gmail SMTP
- No database required (uses JSON file for car data)
- Responsive design

## Local Development

1. Install dependencies:
`ash
pip install -r requirements.txt
`

2. Set up environment variables (copy .env.example to .env and fill in your values)

3. Run migrations (not required, but Django will create necessary tables):
`ash
python manage.py collectstatic --noinput
`

4. Run the development server:
`ash
python manage.py runserver
`

## Railway Deployment

### Prerequisites

- A Railway account (https://railway.app)
- A GitHub account
- Gmail App Password (for email functionality)

### Steps to Deploy

1. **Push to GitHub:**
   `ash
   git init
   git add .
   git commit -m "Initial commit - Ready for Railway deployment"
   git branch -M main
   git remote add origin https://github.com/Heyyyoo/carrental.git
   git push -u origin main
   `

2. **Deploy on Railway:**
   - Go to https://railway.app and create a new project
   - Select "Deploy from GitHub repo"
   - Choose your repository: Heyyyoo/carrental
   - Railway will automatically detect the Python/Django project

3. **Set Environment Variables in Railway:**
   Go to your Railway project settings â†’ Variables and add:
   - SECRET_KEY: Generate a secure secret key (you can use python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
   - DEBUG: Set to False for production
   - ALLOWED_HOSTS: Set to your Railway domain (e.g., your-app.up.railway.app) - Railway will provide this
   - EMAIL_HOST_USER: Your Gmail address
   - EMAIL_HOST_PASSWORD: Your Gmail App Password
   - CONTACT_RECIPIENT_EMAIL: Email address to receive inquiries

4. **Configure Static Files:**
   Railway will automatically run collectstatic during deployment. Static files will be served via WhiteNoise.

5. **Access Your App:**
   Once deployed, Railway will provide you with a public URL to access your application.

### Important Notes

- Make sure to add your Railway domain to ALLOWED_HOSTS environment variable
- Keep your SECRET_KEY and email credentials secure - never commit them to git
- The media/ folder is included in git, so car images will be deployed
- For production, ensure DEBUG=False to avoid exposing sensitive information

## Project Structure

`
car_rental_final_styled/
â”œâ”€â”€ carrental/          # Django project settings
â”œâ”€â”€ cars/               # Cars app
â”œâ”€â”€ templates/          # HTML templates
â”œâ”€â”€ media/              # Car images
â”œâ”€â”€ Procfile            # Railway deployment configuration
â”œâ”€â”€ runtime.txt         # Python version specification
â””â”€â”€ requirements.txt    # Python dependencies
`

## License

MIT
