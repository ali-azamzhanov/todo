import requests
import json

BASE = 'http://127.0.0.1:8000/api/v1/users'

def pretty(r):
    try:
        return json.dumps(r.json(), indent=2, ensure_ascii=False)
    except Exception:
        return r.text

def signup(username, password, email=None):
    data = {'username': username, 'password': password}
    if email:
        data['email'] = email
    r = requests.post(f'{BASE}/signup/', json=data)
    print('SIGNUP', r.status_code)
    print(pretty(r))
    return r

def jwt_login(username, password):
    data = {'username': username, 'password': password}
    r = requests.post(f'{BASE}/jwt/login/', json=data)
    print('JWT LOGIN', r.status_code)
    print(pretty(r))
    return r

if __name__ == '__main__':
    import time
    time.sleep(1)
    u = 'apitestuser'
    p = 'testpass123'
    signup(u, p, email='apitest@example.com')
    jwt_login(u, p)