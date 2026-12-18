# Sensitive data exposure - security headers

checked tesla.com on securityheaders.com, got grade C. X-Frame-Options, X-Content-Type-Options and Strict-Transport-Security present, but Content-Security-Policy, Referrer-Policy and Feature-Policy missing.

![[../assets/Pasted image 20261213124059.png]]

## HSTS
HSTS = HTTP Strict Transport Security. it forces browser to communicate with website using HTTPS instead of HTTP.

```
Strict-Transport-Security: max-age=31536000
```

also checked ssl ciphers with nmap:
```
nmap --script=ssl-enum-ciphers -p 443 tesla.com
```

![[../assets/Pasted image 20261213133207.png]]
