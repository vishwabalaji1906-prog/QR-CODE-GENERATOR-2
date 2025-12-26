import qrcode
import image

myqr=qrcode.make ("https://chatgpt.com/?openaicom_referred=true")
myqr.save("myqr.png",scale=8)
