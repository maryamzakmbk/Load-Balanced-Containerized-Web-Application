from locust import HttpUser, task, between

class CloudUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def calculate(self):
        self.client.get(
            "/calculate?number=12",
            name="/calculate"
        )