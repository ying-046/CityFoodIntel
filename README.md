功能特性：
深度爬虫：支持关键词批量搜索与 POI 详情穿透，自动抓取商家信息。
图片分流：根据高德返回的图片数（2-3张）自动分流，加入到轮播图与推荐菜。
地图联动：实时解析经纬度，在网页端显示高德 3D 实地图表和标记。
热词呈现：自动清洗并统计城市热门美食类型，按权重动态生成前端标签。
安全防封：内置高频请求优化与异常断开保护，确保长效稳定爬取
 
技术栈
后端：Python 3.11 / Flask
前端：HTML5 / CSS3 / JavaScript (Fetch 异步)
爬虫：Requests / Urllib3
数据库：MongoDB
地图服务：高德地图 Web API / JS API 2.0

示例：
搜索页（精确到区县）：
<img width="1887" height="900" alt="image" src="https://github.com/user-attachments/assets/0522c8bd-8f4e-4adb-8f3f-f89e6f9e1c98" />
地区美食热词页：
<img width="1896" height="898" alt="image" src="https://github.com/user-attachments/assets/bcecce07-edd7-473c-8a71-333ed945fc63" />
地区餐饮列表：
<img width="1889" height="892" alt="image" src="https://github.com/user-attachments/assets/66fc56f1-df19-4afe-a55e-c15f1f649938" />
餐饮详细信息：
<img width="1849" height="906" alt="image" src="https://github.com/user-attachments/assets/72a70751-7a16-4fe7-b91d-cd62383a9cbb" />
<img width="1878" height="869" alt="image" src="https://github.com/user-attachments/assets/77450f18-9b99-4570-95ac-2bb42546db20" />
