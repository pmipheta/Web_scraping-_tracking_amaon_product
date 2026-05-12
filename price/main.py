from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv

#load from file .env
load_dotenv()

url = "https://amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"

header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.125 Safari/537.36",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8"
}
response = requests.get(url,headers=header)
response.raise_for_status()
response.status_code
# print(response.status_code)
shopping_page = response.text
soup = BeautifulSoup(shopping_page,"html.parser")
# print(soup.text)

whole_price = soup.find("span", class_="a-price-whole").get_text().replace(",", "")
fraction_price = soup.find("span", class_="a-price-fraction").get_text()

price = float(f"{whole_price}{fraction_price}")

print(price)

title = soup.find(id="productTitle").get_text().strip()
print(title)

buy = int(input("Enter Uhave money can buy this porduct? : "))

if price < buy :
    print("U can buy this product")
    message = f"{title} is on sale for {price}!"

    with smtplib.SMTP(os.environ["SMTP_ADDRESS"], port=587) as connection:
        connection.starttls()
        result = connection.login(os.environ["EMAIL_ADDRESS"], os.environ["EMAIL_PASSWORD"])
        connection.sendmail(
            from_addr=os.environ["EMAIL_ADDRESS"],
            to_addrs=os.environ["EMAIL_ADDRESS"],
            msg=f"Subject:Amazon Price Alert!\n\n{message}\n{url}".encode("utf-8")
        )