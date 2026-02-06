# import random
from makler import makler_monitor
# from selenium import webdriver
# import time
# import requests
# def clean_text(text: str) -> str:
#     return " ".join(text.split())  # убирает \n, лишние пробелы, табы

# def asd():
#     product_list = makler_monitor()
#     text_product = []

#     # Берём только первые 3 элемента
#     for product in product_list[:3]:
#         text = (
#             f'заголовок: {clean_text(product["title"])}\n'
#             f'цена: {clean_text(product["price"])}\n'
#             f'текст объявления: {clean_text(product["descript"])}\n'
#         )
#         text_product.append(text)

#     final_text = (
#         "Вот последние объявления о продаже монитора:\n\n"
#         + "\n".join(text_product)
#     )

#     print(final_text)

import time

start = time.perf_counter()
result = makler_monitor(current_offset=0 , new_offset=3,url="https://makler.md/ru/computers-and-office-equipment/peripherals/monitors")
end = time.perf_counter()

print(f"Время выполнения: {end - start:.3f} сек")

# mas = []

# for i in range(30):
#     num = 1 + i
#     mas.append(num)

# print(mas[4:10])

# https://makler.md/ru/computers-and-office-equipment/peripherals/monitors?list&currency_id=5&list=detail
# driver = webdriver.Firefox()
# driver.get("https://makler.md")
# time.sleep(5)
# driver.get("https://makler.md/ru/computers-and-office-equipment/peripherals/monitors?list&region[]=3&city[]=1112&city[]=1113&city[]=2&city[]=1248&city[]=4&city[]=3129&city[]=2597&city[]=5&city[]=41&city[]=43&city[]=1250&city[]=3465&city[]=1519&city[]=1249&city[]=1251&price_min=500&price_max=3000&currency_id=1&list=detail")
# time.sleep(5)
# headers= {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:147.0) Gecko/20100101 Firefox/147.0",
#     "X-Tawk-Token":	"eyJhbGciOiJFUzI1NiIsInR5cCI6IkpXVCIsImtpZCI6InZpc2l0b3ItYXBwbGljYXRpb24tc2VydmVyLTIwMjEwMjIifQ.eyJwaWQiOiI2OGI5NDE1NDY5OTlkYTE5MjU0MDdlY2IiLCJ2aWQiOiI2OGI5NDE1NDY5OTlkYTE5MjU0MDdlY2ItU0dwTGFjRHJiNHBVN1I5a1RGT3NoIiwic2lkIjoiNjk3YjIwZTQwOTAxNjM1YjY5MGQ3MGMzIiwiaWF0IjoxNzY5Njc3MDI4LCJleHAiOjE3Njk2Nzg4MjgsImp0aSI6IjdlSW5MTWRNczFjdGU1VFlvdW9yViJ9.OZS63zwZ6DSUSBHZ7TpAa2GKF5tsYr4pljGnXMHTVvfc7xFS8xlcncabh06kA3jImb5sDp9Wdz3xjEvDpDk_rQ",
#     "Accept": "*/*"
# }
# print(requests.get("https://makler.md", headers=headers).status_code)