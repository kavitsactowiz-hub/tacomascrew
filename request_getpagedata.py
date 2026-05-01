import requests
from lxml import html
import json

headers = {
  'accept': 'application/json, text/plain, */*',
  'accept-language': 'en-US,en;q=0.9',
  'if-modified-since': 'Tue, 28 Apr 2026 10:56:38 GMT',
  'if-none-match': 'W/"d0516f0588e7457e9d255557ea263a9b"',
  'priority': 'u=1, i',
  'referer': 'https://www.tacomascrew.com/Product/532-411',
  'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
  'sec-ch-ua-mobile': '?0',
  'sec-ch-ua-platform': '"Windows"',
  'sec-fetch-dest': 'empty',
  'sec-fetch-mode': 'cors',
  'sec-fetch-site': 'same-origin',
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
  'x-requested-with': 'XMLHttpRequest',
  'Cookie': 'CurrentLanguageId=a26095ef-c714-e311-ba31-d43d7e4e88b2; SetContextLanguageCode=en-us; CurrentCurrencyId=30b432b9-a104-e511-96f5-ac9e17867f77; SetContextPersonaIds=d06988c0-9358-4dbb-aa3d-b7be5b6a7fd9; XCONNECT_VISIT_ID=dddb35fe-6745-43e3-bfec-dc1cea4751a2; XCONNECT_VISITOR_ID=7275407f-3001-4313-9c42-781bb06d53cd; InsiteCacheId=b7197603-2460-4ce7-8d7c-9b05f4edb7fd; _gcl_au=1.1.812196693.1777373085; _gid=GA1.2.1485126787.1777373087; CurrentFulfillmentMethod=Ship; CurrentPickUpWarehouseId=77e8c4e8-309f-4dbc-9532-ab9800d1fa32; FirstPage=false; XCONNECT_LAST_PAGE_LOAD=%2fProduct%2f532-411; _dc_gtm_UA-38296018-1=1; RecentlyViewedProducts=%5b%7b%22Key%22%3a%22532-411%22%2c%22Value%22%3a%222026-04-28T10%3a56%3a31.4182143%2b00%3a00%22%7d%5d; _ga=GA1.1.1233462409.1777373086; _ga_XZLHCD4MQE=GS2.1.s1777373086$o1$g1$t1777373820$j27$l0$h426915218; CurrentCurrencyId=30b432b9-a104-e511-96f5-ac9e17867f77; CurrentLanguageId=a26095ef-c714-e311-ba31-d43d7e4e88b2; SetContextLanguageCode=en-us; XCONNECT_VISITOR_ID=7275407f-3001-4313-9c42-781bb06d53cd'
}

cookies = {
    'CurrentLanguageId': 'a26095ef-c714-e311-ba31-d43d7e4e88b2',
    'SetContextLanguageCode': 'en-us',
    'CurrentCurrencyId': '30b432b9-a104-e511-96f5-ac9e17867f77',
    'XCONNECT_VISITOR_ID': '7275407f-3001-4313-9c42-781bb06d53cd',
    '_gcl_au': '1.1.812196693.1777373085',
    '_gid': 'GA1.2.1485126787.1777373087',
    'SetContextPersonaIds': 'd06988c0-9358-4dbb-aa3d-b7be5b6a7fd9',
    'XCONNECT_VISIT_ID': '0bdf2a94-c993-491c-a8c3-7a9056ea0080',
    'InsiteCacheId': '9500cce8-f618-4558-923f-b1bf27a2d187',
    'FirstPage': 'false',
    'CurrentFulfillmentMethod': 'Ship',
    'CurrentPickUpWarehouseId': '77e8c4e8-309f-4dbc-9532-ab9800d1fa32',
    '_dc_gtm_UA-38296018-1': '1',
    '_ga_XZLHCD4MQE': 'GS2.1.s1777439809$o4$g1$t1777439812$j57$l0$h85288427',
    '_ga': 'GA1.1.1233462409.1777373086',
    'XCONNECT_LAST_PAGE_LOAD': '%2fPartialViews%2fAccount-PasswordInputDirective',
    'RecentlyViewedProducts': '%5b%7b%22Key%22%3a%22532-411%22%2c%22Value%22%3a%222026-04-29T05%3a16%3a53.3018172%2b00%3a00%22%7d%5d',
}

json_data = {
    'productPriceParameters': [
        {
            'productId': '5b74c09d-6deb-45f6-a16b-ab9101524ee3',
            'unitOfMeasure': 'EA',
            'qtyOrdered': 1,
        },
    ],
}


def getPageData(url,params_data=None,cookies=None,json_data=None):
    data = requests.get(url,params=params_data,cookies=cookies,headers=headers,json=json_data)

    return data


def extractJsonData(url):
    try:
        data = getPageData(url)
        if data.status_code == 200:
            root = html.fromstring(data.text)
            scriptdatastr = root.xpath('string(//script[contains(@id,"__NEXT_DATA__")])')
            finaljsondata = json.loads(scriptdatastr.strip())
            return finaljsondata
        else:
            print(data.status_code)
    except Exception as e:
        print(f"Error :  {e} - url : {url}")


def getRealTimePricing(url,apidata):
    try:
        json_data["productPriceParameters"][0] = apidata
        data = requests.post('https://www.tacomascrew.com/api/v1/realtimepricing', cookies=cookies, headers=headers, json=json_data)
        if data.status_code == 200:
           return json.loads(data.text)
        else:
            print(data.status_code)
    except Exception as e:
        print(f"Error :  {e} - url : {url}")

def getDetailofProduct(apidata):
    id = apidata.get("productId")
    response = requests.get(
        f'https://www.tacomascrew.com/api/v1/products/{id}?addToRecentlyViewed=true&applyPersonalization=true&expand=documents,specifications,styledproducts,htmlcontent,attributes,crosssells,pricing,relatedproducts,brand&getLastPurchase=true&includeAlternateInventory=true&includeAttributes=IncludeOnProduct,NotFromCategory&replaceProducts=false',
        cookies=cookies,
        headers=headers,
    )
    if response.status_code == 200:
        return json.loads(response.text)
    else:
        print(response.status_code)

# jdata = getPerPageJsonDataFromApi("https://www.sigmaaldrich.com/api",1)
# print(jdata)