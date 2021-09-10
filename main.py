import pywhatkit as kit
import credentials

PHONE_NUMBER = credentials.PHONE_NUMBER
MESSAGE = credentials.MESSAGE
MINUTE = credentials.MINUTE
HOUR = credentials.HOUR

kit.sendwhatmsg(
    PHONE_NUMBER,
    MESSAGE,
    HOUR,
    MINUTE,
    10,
    True
)
