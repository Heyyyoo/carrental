Car Rental (No DB) — Django Project (SMTP Gmail)
================================================

This project is a lightweight Django app without a database. Cars are read from cars/cars_data.json
and images are stored in media/car_images/. The app is preconfigured to send emails via Gmail SMTP
using the sender key.boardaxiom1@gmail.com. Replace EMAIL_HOST_PASSWORD in carrental/settings.py with your App Password.

To change sample images: replace files in media/car_images/ (keep same filenames) or edit cars/cars_data.json.
