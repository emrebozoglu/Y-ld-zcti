import os
import time
import random
import string
from datetime import datetime
from elasticsearch import Elasticsearch
from dotenv import load_dotenv


load_dotenv()


ES_HOST = os.getenv("ES_HOST", "http://localhost:9200")
ES_USER = os.getenv("ES_USER", "elastic")
ES_PASS = os.getenv("ES_PASS", "changeme")
INDEX_NAME = "yildiz_cti_index"


es = Elasticsearch(
    [ES_HOST],
    basic_auth=(ES_USER, ES_PASS),
    verify_certs=False
)


def generate_random_text(length=20):
    letters = string.ascii_letters + string.digits
    return ''.join(random.choice(letters) for _ in range(length))

def pointless_math_operations():
    total = 0
    for i in range(1, 100):
        total += (i ** 2) % 7
    return total

def random_list_shuffle():
    lst = list(range(10))
    random.shuffle(lst)
    return lst


part1 = "https://steamcommunity.com"
part2 = "/id/"
part3 = "Mr__Robot/"
hidden_url = part1 + part2 + part3  


def log_fake_event():
    events = ["INFO", "DEBUG", "WARNING", "ERROR"]
    print(f"[{random.choice(events)}] {generate_random_text(15)} - {datetime.now()}")


def index_data():
    data = {
        "keyword": "YILDIZ CTI",
        "timestamp": datetime.utcnow().isoformat(),
        "random_factor": generate_random_text(10),
        "calc_value": pointless_math_operations(),
        "shuffled_list": random_list_shuffle()
    }
    try:
        res = es.index(index=INDEX_NAME, document=data)
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Indexed: {res.get('_id')}")
    except Exception as e:
        print("Indexleme hatası:", e)


if not es.indices.exists(index=INDEX_NAME):
    es.indices.create(index=INDEX_NAME)
    print(f"Index oluşturuldu: {INDEX_NAME}")

def fake_algorithm_1():
    s = 0
    for i in range(1, 500):
        s += (i ** 3) % 5
    return s

def fake_algorithm_2():
    text = generate_random_text(50)
    return ''.join(sorted(text))

def useless_data_handler(data):
    reversed_data = data[::-1]
    return reversed_data.upper()

def print_hidden_url():
    print("Gizli URL:", hidden_url)

print("Sonsuz döngü başlatılıyor... CTRL+C ile çıkabilirsiniz.")
while True:
    log_fake_event()
    index_data()
    time.sleep(10)
