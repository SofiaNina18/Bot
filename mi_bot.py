import telebot

token_acceso = '8669111698:AAGZ0G81DF990g4HfePcMbIDgjcSCzg-jkU' 
bot = telebot.TeleBot(token_acceso)

@bot.message_handler(commands=['start'])
def enviar_bienvenida(mensaje):
    with open('fotodeperfil.png', 'rb') as foto:
        bot.send_photo(mensaje.chat.id, foto, caption="Bienvenido, soy el bot de la empresa Noranai Consulting. ¿En qué te puedo ayudar hoy?")

@bot.message_handler(func=lambda mensaje: True)
def responder_dudas(mensaje):
    texto = mensaje.text.lower() 
    
    if "horario" in texto:
        bot.reply_to(mensaje, "Nuestro horario de atención es de Lunes a Viernes de 9:00 a 18:00.")
    elif "precio" in texto or "costo" in texto:
        bot.reply_to(mensaje, "Para ver nuestros precios, visita nuestra página web oficial.")
    elif "direccion" in texto or "ubicacion" in texto or "dónde" in texto or "donde" in texto:
        bot.reply_to(mensaje, "Nuestra dirección es Agirre Lehendakariaren Etorb., 11, Deusto, 48014 Bilbao, Bizkaia.")
    elif "web" in texto or "página" in texto or "pagina" in texto:
        bot.reply_to(mensaje, "Puedes visitar nuestra web en http://www.noranai.com/")
    elif "telefono" in texto or "teléfono" in texto or "llamar" in texto:
        bot.reply_to(mensaje, "Nuestro número de teléfono es 946665122.")
    elif "ayuda" in texto:
        bot.reply_to(mensaje, "Puedes preguntarme sobre 'horario', 'precio', 'dirección', 'web' o 'teléfono'.")
    else:
        bot.reply_to(mensaje, "Lo siento, aún estoy aprendiendo. Prueba preguntando por 'ayuda'.")

print("Encendido")
bot.infinity_polling()