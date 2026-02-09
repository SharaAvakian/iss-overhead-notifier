import requests
from datetime import datetime
import smtplib
import time

email = "sharaavakian@gmail.com"
password = "YOUR_APP_PASSWORD"  # Use Gmail App Password
MY_LAT = 51.507351
MY_LONG = -0.127758

def is_overhead():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()

    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    return MY_LAT-5 <= iss_latitude <= MY_LAT+5 and MY_LONG-5 <= iss_longitude <= MY_LONG+5

def is_night():
    parameters = {
        "lat": MY_LAT,
        "lng": MY_LONG,
        "formatted": 0,
    }

    response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    response.raise_for_status()
    data = response.json()

    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

    time_now = datetime.utcnow().hour
    return time_now >= sunset or time_now <= sunrise

while True:
    time.sleep(60)
    if is_night() and is_overhead():
        connection = smtplib.SMTP("smtp.gmail.com", 587)
        connection.starttls()
        connection.login(user=email, password=password)
        msg = "Subject: Look Up\n\nThe ISS is above you in the sky.\n"
        connection.sendmail(from_addr=email, to_addrs="shar.avak.2000@gmail.com", msg=msg)
        connection.quit()
