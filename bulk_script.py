from elasticsearch import Elasticsearch, helpers
import csv
from dotenv import load_dotenv
import os

load_dotenv()

# Connexion au cluster
# es = Elasticsearch(hosts = "http://localhost:9200")

es = Elasticsearch(hosts = "https://elastic:" + os.getenv("ELASTIC_PASSWORD") + "@localhost:9200",
                   ca_certs="./ca/ca.crt")

with open('EmployerReviews.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    helpers.bulk(es, reader, index='reviews')
