import requests
import time

def get_user_data(uid):
    url = f"https://users.roblox.com/v1/users/{uid}"
    try:
        response = requests.get(url)
        if response.status_code == 429:
            return 'rate_limited', None
        elif response.status_code == 200:
            data = response.json()
            return 'success', {
                'id': uid,
                'name': data.get('name', ''),
                'created': data.get('created', '')
            }
        else:
            return 'error', None
    except Exception as e:
        return 'error', None

def main():
    with open('ids.txt', 'r') as f:
        ids = [line.strip() for line in f if line.strip()]
    
    with open('logs.txt', 'a') as log_file:
        for uid in ids:
            while True:
                status, user_data = get_user_data(uid)
                if status == 'success':
                    log_file.write(f"{uid}-{user_data['name']}:{user_data['created']}\n")
                    log_file.flush()
                    break
                elif status == 'rate_limited':
                    time.sleep(3)
                else:
                    break

if __name__ == "__main__":
    main()