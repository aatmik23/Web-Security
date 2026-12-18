# SQL injection defence

defence 1: parameterized statements
- input is used safely as parameter, not joined in query string
- safe: `SELECT * FROM users WHERE email = ?`
- unsafe: `"SELECT * FROM users WHERE email = '" + email + "'"`

defence 2: sanitizing input

![[../assets/Pasted image 20261212203329.png]]
