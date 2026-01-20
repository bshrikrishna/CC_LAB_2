from locust import HttpUser, task, between
import random

class MyEventsUser(HttpUser):
    wait_time = between(0.5, 1.5)

    def on_start(self):
        # Simulate logged-in browser user
        self.headers = {
            "User-Agent": "LocustLoadTest",
            "Accept": "text/html"
        }

    @task
    def view_my_events(self):
        user_id = f"locust_user_{random.randint(1, 100)}"

        with self.client.get(
            f"/my-events?user={user_id}",
            headers=self.headers,
            name="/my-events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Failed to load my-events")
            else:
                response.success()
