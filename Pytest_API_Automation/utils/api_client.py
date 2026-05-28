import requests
from config.hearders import headers

class APIClient:
    @staticmethod
    def get(url):
        return requests.get(url, headers=headers)
    
    @staticmethod
    def post(url, payload):
        return requests.post(url, headers=headers, json=payload)
    
    @staticmethod
    def put(url, payload):
        return requests.put(url, json=payload, headers=headers)
    
    @staticmethod
    def delete(url):
        return requests.delete(url, headers=headers)