import pywhatkit
import credentials

PHONE_NUMBER = credentials.PHONE_NUMBER
MESSAGE = credentials.MESSAGE
MINUTE = credentials.MINUTE
HOUR = credentials.HOUR

pywhatkit.sendwhatmsg(PHONE_NUMBER, MESSAGE, HOUR, MINUTE)
