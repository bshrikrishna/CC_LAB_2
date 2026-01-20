from locust import HttpUser, task, between
import random

class EventsUser(HttpUser):
    wait_time = between(0.5, 1.5)

    def on_start(self):
        """
        Simulate a logged-in user by setting headers once
        """
        self.headers = {
            "User-Agent": "LocustLoadTest",
            "Accept": "text/html"
        }

    @task
    def view_events(self):
        user_id = f"locust_user_{random.randint(1, 100)}"

        with self.client.get(
            f"/events?user={user_id}",
            headers=self.headers,
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Failed to load events")
            else:
                response.success()
