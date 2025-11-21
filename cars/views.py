import json
import os
from pathlib import Path
from datetime import date
from django.shortcuts import render
from django.conf import settings
from django.core.mail import send_mail
from django import forms
from django.http import Http404
from django.core.exceptions import ValidationError

BASE = Path(__file__).resolve().parent

def load_cars():
    p = BASE / 'cars_data.json'
    with open(p, 'r', encoding='utf-8') as f:
        cars = json.load(f)
    
    # Process all cars uniformly: add cache-busting timestamps to image URLs
    # This ensures images update instantly when files are modified
    media_root = Path(settings.MEDIA_ROOT)
    for car in cars:
        if 'images' in car and isinstance(car['images'], list):
            updated_images = []
            for img in car['images']:
                # Extract just the filename if it already has query params
                img_filename = img.split('?')[0] if '?' in img else img
                img_path = media_root / 'car_images' / img_filename
                # Add modification time as cache-buster if file exists
                if img_path.exists():
                    try:
                        mtime = int(img_path.stat().st_mtime)
                        updated_images.append(f"{img_filename}?v={mtime}")
                    except (OSError, ValueError):
                        # If we can't get mtime, use filename as-is
                        updated_images.append(img_filename)
                else:
                    updated_images.append(img_filename)
            car['images'] = updated_images
    
    return cars

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    mobile = forms.CharField(max_length=30, required=False)
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='Start Date',
        help_text='Pick-up date'
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        label='End Date',
        help_text='Return date'
    )
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 4}), required=False, label='Additional Message')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        today = date.today().isoformat()
        self.fields['start_date'].widget.attrs['min'] = today
        self.fields['end_date'].widget.attrs['min'] = today
    
    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if start_date and end_date:
            if start_date < date.today():
                raise ValidationError({'start_date': 'Start date cannot be in the past.'})
            if end_date < start_date:
                raise ValidationError({'end_date': 'End date must be after start date.'})
        
        return cleaned_data

def car_list(request):
    cars = load_cars()
    # Ensure MEDIA_URL has a trailing slash and starts with /
    media_url = settings.MEDIA_URL
    if not media_url.startswith('/'):
        media_url = '/' + media_url
    if not media_url.endswith('/'):
        media_url += '/'
    return render(request, 'cars/car_list.html', {'cars': cars, 'MEDIA_URL': media_url})

def car_detail(request, slug):
    cars = load_cars()
    car = next((c for c in cars if c['slug']==slug), None)
    if not car:
        raise Http404("Car not found")
    sent = False
    total_cost = None
    rental_days = None
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            start_date = data['start_date']
            end_date = data['end_date']
            
            # Calculate rental days and total cost
            rental_days = (end_date - start_date).days + 1
            if car.get('price_per_day'):
                price_per_day = float(car['price_per_day'])
                total_cost = rental_days * price_per_day
            
            subject = f"Car Rental Inquiry: {car['name']}. From: {data['name']} <{data['email']}>"
            body = f"""New rental inquiry for {car['name']}

Name: {data['name']}
Email: {data['email']}
Mobile: {data.get('mobile', 'N/A')}

Rental Period:
Start Date: {start_date.strftime('%B %d, %Y')}
End Date: {end_date.strftime('%B %d, %Y')}
Duration: {rental_days} day(s)
"""
            if total_cost:
                body += f"Total Cost: ₱{total_cost:,.2f} (₱{car['price_per_day']} per day)\n"
            
            body += f"""
Additional Message:
{data.get('message', 'N/A')}
"""
            recipient = getattr(settings, 'CONTACT_RECIPIENT_EMAIL', 'june85933@gmail.com')
            send_mail(subject, body, settings.DEFAULT_FROM_EMAIL, [recipient])
            sent = True
    else:
        form = ContactForm()
    
    # Ensure MEDIA_URL has a trailing slash and starts with /
    media_url = settings.MEDIA_URL
    if not media_url.startswith('/'):
        media_url = '/' + media_url
    if not media_url.endswith('/'):
        media_url += '/'
    return render(request, 'cars/car_detail.html', {
        'car': car, 
        'form': form, 
        'sent': sent, 
        'MEDIA_URL': media_url,
        'total_cost': total_cost,
        'rental_days': rental_days
    })
