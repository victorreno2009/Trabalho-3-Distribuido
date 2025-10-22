from locust import HttpUser, task, between

class WordpressUser(HttpUser):
    wait_time = between(1, 3)  # tempo entre requisições

    @task(3)
    def post_imagem_1mb(self):
        self.client.get("/?p=1")  # exemplo: post com imagem de 1MB

    @task(2)
    def post_texto_400kb(self):
        self.client.get("/?p=2")  # exemplo: post com texto de 400KB

    @task(1)
    def post_imagem_300kb(self):
        self.client.get("/?p=3")  # exemplo: post com imagem de 300KB
