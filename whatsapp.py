import pywhatkit


phone_number = "+917084835520"   

# Message
message = "Hey Happy Birthday to you"

# Time (24-hour format)
hour = 12    
minute = 15

pywhatkit.sendwhatmsg(phone_number, message, hour, minute)

print("Message scheduled successfully!")