
import requests
from bs4 import BeautifulSoup as BS

URL = 'https://bestchange.biz/ru/blog'

HEADERS = {
    'Accept': 'text/html',
    'User-Agent': 'Mozilla/5.0'
}


# 1
def get_html(url, params=None):
    response = requests.get(
        url,
        headers=HEADERS,
        params=params
    )
    return response


# 2
def get_data(html):
    bs = BS(html, features='html.parser')

    items = bs.find_all(
        'div',
        class_='flex flex-none! flex-col gap-3 md:flex-row-reverse md:justify-between'
    )

    iuca_list = []

    for item in items:
        title = item.find(
            'h2',
            class_='text-label-primary text-h3 lg:text-h2'
        )

        date = item.find(
            'span',
            class_='text-caption-regular-12 lg:text-body-regular-14'
        )

        if title and date:
            iuca_list.append({
                'title': title.get_text(strip=True),
                'date': date.get_text(strip=True)
            })

    return iuca_list


# 3
def parsing_iuca():
    iuca_list_2 = []

    for page in range(1, 2):
        response = get_html(URL, params={'page': page})

        if response.status_code == 200:
            iuca_list_2.extend(get_data(response.text))
        else:
            raise Exception('Ошибка парсинга')

    return iuca_list_2


print(parsing_iuca())
