import requests, pandas as pd, json, time

class SmileAPI:
    def __init__(self, token, updated_at_min, data_type):
        self.cursor = ''
        self.data_type = data_type
        self.updated_at_min = updated_at_min
        self.url = f"https://api.smile.io/v1/{self.data_type}/"
        self.payload = json.dumps({"limit": 250, 'updated_at_min': self.updated_at_min, 'cursor': self.cursor})
        self.headers = {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json'
        }
        self.data = pd.DataFrame()

    def request(self, method="GET"):
        response = requests.request(method, self.url, headers=self.headers, data=self.payload)
        print(response)
        return response

    def fetch_data(self):
        i = 0
        while self.cursor is not None:
            i += 1
            response = self.request().json()
            self.data = pd.concat([self.data, pd.DataFrame(response[self.data_type])], ignore_index=True)
            print(i, response['metadata']['next_cursor'])
            self.cursor = response['metadata']['next_cursor']
            new_payload = json.loads(self.payload)
            new_payload['cursor'] = response['metadata']['next_cursor']
            self.payload = json.dumps(new_payload)
            time.sleep(2)
        print("Done")
        return self.data