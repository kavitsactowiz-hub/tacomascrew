import json
from lxml import html
from request_getpagedata import getPageData
from concurrent.futures import ThreadPoolExecutor
import requests

def process(row):
    headers = {
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
  }

    data = requests.get(row,headers=headers)
    # data = getPageData(row)
    if data.status_code == 200:
        root = html.fromstring(data.text)
        scriptdatastr = root.xpath('string(//script[contains(@id,"__NEXT_DATA__")])')
        finaljsondata = json.loads(scriptdatastr.strip())

        item = finaljsondata.get("getProductSearchResults")
        print (item)
    # with open("version8.json","w",encoding="utf-8") as f:
    #     json.dump(finaljsondata,f)

process('https://www.sigmaaldrich.com/GB/en/products/analytical-chemistry')