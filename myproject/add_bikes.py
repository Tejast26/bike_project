import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from app.models import Bike

# Add bikes
bikes_data = [
    {'company': 'KTM', 'model_name': 'Duke 390 GT', 'cost': 375000},
    {'company': 'Hero', 'model_name': 'XPulse 200', 'cost': 95000},
    {'company': 'Aprilia', 'model_name': 'Tuono 660', 'cost': 665000},
]

for bike_info in bikes_data:
    bike, created = Bike.objects.get_or_create(**bike_info)
    if created:
        print(f"Added: {bike.company} {bike.model_name}")
    else:
        print(f"Already exists: {bike.company} {bike.model_name}")

print("Done!")
