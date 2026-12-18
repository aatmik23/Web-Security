# Broken authentication

owasp top 10 2017 A2 page screenshot. main points:

application is vulnerable if:
- allows credential stuffing (list of valid usernames and passwords)
- permits brute force or other automated attacks
- permits default, weak or well-known passwords like Password1 or admin/admin
- weak credential recovery, knowledge-based answers
- plain text or weakly hashed passwords
- missing or ineffective multi-factor authentication
- session ids exposed in URL, not rotated after login, not invalidated after logout

how to prevent:
- multi-factor authentication
- do not ship default credentials
- weak password checks, test against top 10000 worst passwords
- same error message everywhere so account enumeration is not possible
- limit failed login attempts, log and alert
- server-side secure session manager, new random session id after login

![Screenshot](../assets/Pasted%20image%2020261212204636.png)
