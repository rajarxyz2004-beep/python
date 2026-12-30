#Task 1: Fetch the Web Page

import requests
from bs4 import BeautifulSoup

url = "https://contentitvedant.github.io/Railway_Booking/index.html"

response = requests.get(url)

print("Status Code :",response.status_code)
print("Page Fetched Successfully")

#Task 2: Extract all Train Numbers

import requests
from bs4 import BeautifulSoup

url = "https://contentitvedant.github.io/Railway_Booking/trains.html"

response = request.get(url)
soup = BeautifulSoup(response.text, "html.parser")

train_numbers = soup.find_all(class_="train-number")


print("Train Numbers on IndRail:")
print("=" * 30)
for item in train_numbers:
    print(item.get_text())

#Task 3: Extract Full Train Schedule as a Table

import requests
from bs4 import BeautifulSoup

url = "https://contentitvedant.github.io/Railway_Booking/trains.html"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find(id="train-schedule-table")
rows = table.find("tbody").find_all("tr")

print("Train Schedule:")
print("=" * 60)

for row in rows:
    cells = row.find_all("td")
    train_no = cells[0].get_text()
    train_name = cells[1].get_text()
    from_stn = cells[2].get_text()
    to_stn = cells[3].get_text()
    departure = cells[4].get_text()
    arrival = cells[5].get_text()
    duration = cells[6].get_text()

print(train_no, "|", train_name)
print("     From :", from_stn, "=> To :", to_stn)
print("     Departure :", departure, "| Arrival :", arrival, "| Duration :", duration)
print("-" * 60)

#Task 4: Extract Passenger Records from the Passengers Page

import requests
from bs4 import BeautifulSoup

url = "https://contentitvedant.github.io/Railway_Booking/passengers.html"

response = requests.get(url)
soup     = BeautifulSoup(response.text, "html.parser")

table = soup.find(id="passenger-records-table")
rows  = table.find("tbody").find_all("tr")

print("Passenger Records:")
print("=" * 60)

for row in rows:
    pnr  = row["data-pnr"]
    name = row.find(class_="passenger-name").get_text()
    date = row.find(class_="journey-date").get_text()
    cls  = row.find(class_="travel-class").get_text()
    seat = row.find(class_="seat-number").get_text()
    fare = row.find(class_="fare").get_text()
    
    print("PNR  :", pnr)
    print("Name :", name)
    print("Date :", date, "| Class :", cls, "| Seat :", seat, "| Fare : Rs.", fare)
    print("-" * 60)

#Task 5: Extract Seat Availability Data

import requests
from bs4 import BeautifulSoup
url = "https://contentitvedant.github.io/Railway_Booking/seat-availability.html"

response = requests.get(url)
soup     = BeautifulSoup(response.text, "html.parser")

table = soup.find(id="seat-availability-table")
rows  = table.find("tbody").find_all("tr")

print("Seat Availability Report:")
print("=" * 60)

for row in rows:
    train_no   = row["data-train"]
    train_name = row.find(class_="train-name").get_text()
    seats_sl   = row.find(class_="seats-sl").get_text()
    seats_3a   = row.find(class_="seats-3a").get_text()
    seats_2a   = row.find(class_="seats-2a").get_text()
    seats_1a   = row.find(class_="seats-1a").get_text()

    print("Train", train_no, "-", train_name)
    print("  SL :", seats_sl, "| 3A :", seats_3a, "| 2A :", seats_2a, "| 1A :", seats_1a)
    print("-" * 60)
