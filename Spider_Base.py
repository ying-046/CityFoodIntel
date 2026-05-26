import requests
import time

def crawl_basic_info(city_name, api_key):
    all_restaurants = []
    url = "https://restapi.amap.com/v3/place/text"

    for page in range(1, 3):
        params = {
            "key": api_key,
            "keywords": f"{city_name} 美食",
            "city": city_name,
            "citylimit": "true",
            "types": "050000",
            "offset": 20,
            "page": page,
            "extensions": "all"
        }
        try:
            res = requests.get(url, params=params, timeout=10).json()
            if "pois" not in res: break

            for poi in res["pois"]:
                biz_ext = poi.get("biz_ext", {})
                item = {
                    "id": poi.get("id"),
                    "name": poi.get("name", "未知餐厅"),
                    "score": biz_ext.get("rating") if biz_ext.get("rating") else "4.2",
                    "price": biz_ext.get("cost") if biz_ext.get("cost") else "85",
                    "address": f"{poi.get('pname', '')}{poi.get('cityname', '')}{poi.get('adname', '')}{poi.get('address', '')}",
                    "type": poi.get("type", "").split(";")[-1] if poi.get("type") else "美食",
                    "location": poi.get("location", ""),
                    "search_city": city_name
                }
                all_restaurants.append(item)
            time.sleep(0.1)
        except Exception as e:
            print(f"爬取报错: {e}")
            break

    return all_restaurants