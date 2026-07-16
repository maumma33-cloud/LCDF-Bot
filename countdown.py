from datetime import datetime
from zoneinfo import ZoneInfo
from config import YEAR, MONTH, DAY, HOUR, MINUTE

def get_countdown():
    now = datetime.now(ZoneInfo("America/Mexico_City"))
    event = datetime(YEAR, MONTH, DAY, HOUR, MINUTE, tzinfo=ZoneInfo("America/Mexico_City"))

    if now >= event:
        return (
            "🎉 ¡YA COMENZÓ!\n\n"
            "📺 La Casa de los Famosos México ya está al aire."
        )

    diff = event - now

    days = diff.days
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60
    seconds = diff.seconds % 60

    return f"""━━━━━━━━━━━━━━━━━━

🏠 LA CASA DE LOS FAMOSOS MÉXICO

⏳ CUENTA REGRESIVA

📅 {days} días
🕒 {hours} horas
⏰ {minutes} minutos
⌛ {seconds} segundos

📺 Estreno:
26 de julio · 8:30 PM

━━━━━━━━━━━━━━━━━━"""
