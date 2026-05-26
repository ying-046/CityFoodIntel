from database_manager import DBManager

db = DBManager()

# 模拟一条餐厅数据
test_data = [{
    "店铺名称": "测试火锅店",
    "评分": 4.5,
    "详细地址": "上海市黄浦区南京东路123号",
    "坐标": "121.482,31.233"
}]

# 存入数据库
print("正在尝试存入数据...")
db.save_restaurants("上海", "火锅", test_data)

# 验证读取
print("正在读取缓存...")
cached = db.get_cached_restaurants("上海", "火锅")
print(f"读取到的数据: {cached}")