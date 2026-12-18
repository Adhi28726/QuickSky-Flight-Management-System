from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [("booking", "0001_initial")]
    operations = [migrations.AddConstraint(model_name="booking", constraint=models.UniqueConstraint(fields=["flight", "seat_num"], name="unique_flight_seat"))]
