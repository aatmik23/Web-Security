# XXE notes

xxe = attacking systems that parse XML input. abuse SYSTEM entity and get malicious result. attacks include denial of service, local file disclosure, remote code execution.

![[../assets/Pasted image 20261213133519.png]]

basic entity example, `<!ENTITY from "Heath&Amber">` and then `&from;` is replaced by that value in document.

![[../assets/Pasted image 20261213134136.png]]

## exploiting xxe to retrieve files

classic xxe payloads for /etc/passwd, different doctype styles. SYSTEM and PUBLIC are almost synonym. for windows file is `file:///c:/boot.ini`

![[../assets/Pasted image 20261213134000.png]]

tried uploading text.xml in juice shop complaint file upload with xxe payload for /etc/passwd.

![[../assets/Pasted image 20261213152528.png]]

juice shop blocked it - error 410, "B2B customer complaints via file upload have been deprecated for security reasons (text.xml)". so xml upload not allowed there.

![[../assets/Pasted image 20261213153858.png]]

## portswigger lab - xxe in stock check

sent xml in productId with entity pointing to file:///etc/passwd, response "Invalid product ID" ke saath pura passwd file aa gaya. lab solved type.

![[../assets/Pasted image 20261213194557.png]]

## xxe + ssrf

```
<!DOCTYPE foo [ <!ENTITY xxe SYSTEM "http://169.254.169.254/latest/meta-data/iam/security-credentials/admin"> ]>
```

this hits cloud metadata endpoint and response me AWS credentials aa gaye - AccessKeyId, SecretAccessKey, Token.

![[../assets/Pasted image 20261213200459.png]]

## blind xxe

- Blind XXE = external entity ka result response mein visible nahi hota.
- OAST = external interaction observe karke vulnerability detect karna.
- Error-based XXE = parser errors se information leak hona.
- Hidden attack surface = backend internally XML generate aur parse kar sakta hai.
- XInclude = DOCTYPE ke bina external content include karne ki technique.
- SOAP = XML-based messaging protocol.

xinclude lab: backend apna xml banata hai, doctype add nahi kar sakte, so productId me xinclude bheja:
`<foo xmlns:xi="http://www.w3.org/2001/XInclude"><xi:include parse="text" href="file:///etc/passwd"/></foo>`
response me passwd file aa gaya.

![[../assets/Pasted image 20261213202348.png]]

## svg upload xxe

upload xml and svg if it supports, maybe it supports svg with xml. blog comment me avatar test.svg upload kiya jisme entity file:///etc/hostname ki thi, response 302 found aaya.

![[../assets/Pasted image 20261213204825.png]]

hostname value jo leak hui: a8d170dcd391

![[../assets/Pasted image 20261213204655.png]]
