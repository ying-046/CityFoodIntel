from flask import Flask, render_template, request, jsonify
from database_manager import db_manager
from Spider_Base import crawl_basic_info
from Spider_Detail import fetch_poi_extras
from collections import Counter
import urllib3
from setting1 import AMAP_CONFIG  # 从配置中心安全读取环境密钥

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

BACKUP_IMG = "https://via.placeholder.com/600x400?text=该店暂无实地图片"


@app.route('/')
def index(): return render_template('food_search.html')


@app.route('/food/standby')
def food_standby(): return render_template('food_standby.html', city=request.args.get('city', '长沙'))


@app.route('/food/food_list')
def food_list(): return render_template('food_list.html', city=request.args.get('city', '长沙'))


@app.route('/food/detail')
def food_detail(): return render_template('food_detail.html', name=request.args.get('name', ''))


@app.route('/api/food/search_keywords')
def api_keywords():
    city = request.args.get('city', '长沙')
    data = db_manager.find_by_city(city)

    if not data or (len(data) > 0 and 'images' not in data[0]):
        print(f"[智策系统] 正在进行深度基因缝合: {city}")
        raw_list = []
        try:
            raw_list = crawl_basic_info(city, AMAP_CONFIG["CRAWLER_KEY"])
        except Exception as e:
            print(f" 基础爬虫突发异常: {e}")

        final_data = []
        if raw_list:
            for item in raw_list[:15]:
                p_id = item.get('id')
                try:
                    imgs, loc = fetch_poi_extras(p_id, AMAP_CONFIG["CRAWLER_KEY"])
                except Exception as e:
                    imgs, loc = [], None

                item['images'] = imgs if imgs else []
                if loc: item['location'] = loc
                final_data.append(item)

        if final_data:
            db_manager.save_restaurants(final_data)
            data = final_data

    if data:
        all_types = [i['type'] for i in data]
        top_types = Counter(all_types).most_common(12)
        keywords = [[tag, 18 if idx < 3 else 14] for idx, (tag, count) in enumerate(top_types)]
        return jsonify({"code": 200, "keywords": keywords})
    return jsonify({"code": 200, "keywords": []})


@app.route('/api/food/item_detail')
def api_item_detail():
    name = request.args.get('name')
    detail = db_manager.find_one_restaurant(name)

    if detail:
        img_pool = detail.get('images', [])
        real_imgs = [img for img in img_pool if img and "placeholder.com" not in img]
        img_count = len(real_imgs)

        print(f"[智能分流] 【{name}】 数据库实际图数: {img_count}张")

        if img_count >= 4:
            detail['images'] = real_imgs[0:2]
            detail['dishes'] = [
                {"name": "到店特推·招牌风味菜", "image": real_imgs[2]},
                {"name": "特色风味·厨师长推荐", "image": real_imgs[3]}
            ]

        elif img_count == 3:
            detail['images'] = [real_imgs[0]]
            detail['dishes'] = [
                {"name": "到店必尝", "image": real_imgs[1]},
                {"name": "口碑特推", "image": real_imgs[2]}
            ]

        elif img_count == 2:
            detail['images'] = [real_imgs[0]]
            detail['dishes'] = [
                {"name": "独家珍藏", "image": real_imgs[1]}
            ]

        else:
            detail['dishes'] = []
            detail['images'] = real_imgs if img_count == 1 else [BACKUP_IMG, BACKUP_IMG]

        return jsonify({"code": 200, "data": detail})
    return jsonify({"code": 404})


@app.route('/api/food/list_data')
def api_food_list():
    results = db_manager.find_by_city(request.args.get('city', '长沙'))
    formatted_list = []
    for item in results:
        formatted_list.append({
            "name": item.get("name", "未探测到店名"),
            "score": item.get("score", "4.5"),
            "type": item.get("type", "美食"),
            "address": item.get("address", "暂无详细地址")
        })
    return jsonify({"code": 200, "data": formatted_list})


if __name__ == '__main__':
    app.run(debug=True, use_reloader=False, port=5000)