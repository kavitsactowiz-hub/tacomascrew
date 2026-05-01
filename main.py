import json
from lxml import html
from request_getpagedata import getPageData , getRealTimePricing, getDetailofProduct
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin

ProductUrl = "https://www.tacomascrew.com/api/v1/products/?expand=recentlyviewed"
productDetails=[]
Images=[]

response = getPageData(ProductUrl)
if response.status_code == 200:
    productjson = json.loads(response.text)
    for product in productjson.get("products"):
        for image in product.get("productImages"):       
            Images.append([{
                    "title" : "smallImagePath",
                    "value" : image.get("smallImagePath")
                },
                {
                    "title":"mediumImagePath",
                    "value" : image.get("mediumImagePath")
                },
                {
                    "title":"largeImagePath",
                    "largeImagePath" : image.get("largeImagePath")
                }
            ])
        
        productDetails.append({
            "part": product.get("name"),
            "name" : product.get("shortDescription"),
            "image" : Images,
            "ApiData" : {
                    "productId" : product.get("id"),
                    "unitOfMeasure" : product.get("unitOfMeasure"),
                    "qtyOrdered" : int(product.get("properties").get("boxQuantity").strip())
            }
           
        })


RealtimePriceingUrl = "https://www.tacomascrew.com/api/v1/products/?expand=recentlyviewed"

if productDetails:
    pricingJson = getRealTimePricing(RealtimePriceingUrl,productDetails[0].get("ApiData"))
    price = pricingJson.get("realTimePricingResults")[0].get("unitRegularPrice")
    productDetails[0]["price"] = price

item_Speces =[]
if productDetails:
    details = getDetailofProduct(productDetails[0].get("ApiData"))
    description = details.get("product").get("htmlContent")
    productDetails[0]["description"] = description
    for item in details.get("product").get("attributeTypes"):
        item_Speces.append({
            "title" : item.get("name"),
            "values" : item.get("attributeValues")[0].get("value")
        })

    productDetails[0]["item_Speces"] = item_Speces
    
with open("finaloutput.json","w",encoding="utf-8") as f:
    json.dump(productDetails,f,ensure_ascii=False)