import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def fetch_poi_extras(poi_id, web_service_key):
    url = "https://restapi.amap.com/v3/place/detail"
    params = {
        "id": poi_id,
        "key": web_service_key
    }
    try:
        res = requests.get(url, params=params, verify=False, timeout=5)
        data = res.json()

        if data.get('status') == '1' and data.get('pois'):
            poi_detail = data['pois'][0]

            photos = poi_detail.get('photos', [])

            all_urls = [p['url'] for p in photos if p.get('url')]

            images = all_urls[:4]

            location = poi_detail.get('location', "")

            return images, location

    except Exception as e:
        print(f"抓取异常 [ID:{poi_id}]: {e}")

    return [], ""