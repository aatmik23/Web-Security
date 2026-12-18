# OWASP Juice Shop setup

installed docker on kali and pulled the juice shop image

```
docker pull bkimminich/juice-shop
```

![[assets/Pasted image 20261212151327.png]]
![[assets/Pasted image 20261212152028.png]]

opened localhost:3000, juice shop is running. it is a deliberately vulnerable app for practice.

![[assets/Pasted image 20261212152212.png]]

score board page shows all challenges category wise - injection, xss, broken access control, sensitive data exposure, xxe etc. login jim and login mc safesearch are the injection ones.

![[assets/Pasted image 20261212184847.png]]

## sql basics (before injection)

common sql verbs:
- SELECT - retrieves data from a table
- INSERT - adds data
- DELETE - removes data
- UPDATE - modifies data
- DROP - delete a table
- UNION - combines data from multiple queries

![[assets/Pasted image 20261212184129.png]]

example users table and queries like `SELECT * FROM Users WHERE Country='RU'`

![[assets/Pasted image 20261212184859.png]]

special characters important for injection:
- ' and " - string delimiters
- -- , /* and # - comment delimiters
- * and % - wildcards
- ; - ends sql statement

![[assets/Pasted image 20261212185027.png]]

how input changes the query. normal input test, then test' breaks it, then test' OR 1=1; -- makes condition always true.

![[assets/Pasted image 20261212185410.png]]

## first try on juice shop login

sent login request in burp repeater with email test' - response gave SQLITE_ERROR and leaked the full query: `SELECT * FROM Users WHERE email = 'test'' AND password = '...' AND deletedAt IS NULL`. so email field is injectable and error shows query structure.

![[assets/Pasted image 20261212185806.png]]

then email `test' OR 1=1;--` and any password. logged in as admin@juice-sh.op, got authentication token in response. password check got commented out by --

![[assets/Pasted image 20261212185855.png]]
