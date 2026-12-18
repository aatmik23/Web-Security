# Broken access control

owasp page screenshot. access control failure means user can act outside his permissions - view or edit someone else account, change primary key to another user record, bypass checks by modifying URL. prevention: deny by default, enforce on server side, record ownership check.

![Screenshot](../assets/Pasted%20image%2020261214132517.png)

## types

Discretionary access control (DAC) - owner decides who can access.

Vertical access controls - admin can delete any user account but normal user cannot.
Horizontal access controls - stop user to see other user data.
Context-dependent access controls - user flow based, like after payment you cannot change the cart item.

Vertical privilege escalation - user get the power he shouldnt have. eg opening https://insecure-website.com/admin directly.

## lab 1 - unprotected admin functionality

robots.txt me hi admin panel path mil gaya: `Disallow: /administrator-panel`

![Screenshot](../assets/Pasted%20image%2020261214141911.png)

panel open karke carlos user delete kar diya, lab solved. koi login check hi nahi tha.

![Screenshot](../assets/Pasted%20image%2020261214142021.png)

## lab 2 - admin panel with unpredictable url

hidden admin panel. page source ke script me `var isAdmin = false` aur admin url `/admin-991w3z` hardcode tha. url unpredictable hai but source me dikh raha hai to koi fayda nahi.

![Screenshot](../assets/Pasted%20image%2020261214142219.png)

direct us url pe jaake user delete, lab solved.

![Screenshot](../assets/Pasted%20image%2020261214142312.png)

## role controlled by user

some applications determine user access rights or role at login, then store this information in user-controllable location:
- a hidden field
- a cookie
- a preset query string parameter

lab me cookie me Admin=false tha, burp me Admin=true karke /admin khul gaya.

![Screenshot](../assets/Pasted%20image%2020261214205436.png)

dusre lab me change-email request ke json me roleid:2 tha, response me bhi roleid dikha. roleid change karke admin ban sakte hain.

![Screenshot](../assets/Pasted%20image%2020261214213617.png)

## broken access control from platform misconfiguration

front-end rule: DENY POST, /admin/deleteUser, managers - matlab /admin path block hai.
bypass: request GET / rakho aur header add karo `X-Original-URL: /admin/delete?username=carlos`. front-end ko / dikhta hai, backend X-Original-URL wala path use karta hai.

![Screenshot](../assets/Pasted%20image%2020261214220417.png)

note: username query ko X-Original-URL me append nahi kar sakte the, isliye username ko alag se `/?username=carlos` me bheja aur header me sirf /admin/delete rakha. response 302 to /admin, user deleted.

![Screenshot](../assets/Pasted%20image%2020261214221157.png)
