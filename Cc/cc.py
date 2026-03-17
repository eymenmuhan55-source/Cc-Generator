import discord
from discord.ext import commands
import random
from datetime import datetime

# --- Banka BIN Sözlüğü ---
BANKALAR = {
    "Visa": ["400111", "444455", "453271"],
    "Mastercard": ["510510", "541288", "553012"],
    "Troy": ["979200", "650000"],
    "Amex": ["341234", "371234"]
}

def luhn_kontrol(n):
    r = [int(i) for i in str(n)][::-1]
    return (sum(r[0::2]) + sum(sum(divmod(d * 2, 10)) for d in r[1::2])) % 10 == 0

def veri_uret(miktar):
    sonuclar = []
    banka_listesi = list(BANKALAR.keys())
    
    for _ in range(miktar):
        banka = random.choice(banka_listesi)
        bin_kodu = random.choice(BANKALAR[banka])
        
        # Kart Numarası Üretimi
        uzunluk = 15 if banka == "Amex" else 16
        while True:
            taslak = bin_kodu + "".join([str(random.randint(0, 9)) for _ in range(uzunluk - len(bin_kodu))])
            if luhn_kontrol(taslak):
                break
        
        # Tarih Üretimi (Örn: 05/28)
        ay = str(random.randint(1, 12)).zfill(2)
        yil = random.randint(25, 30) # 2025-2030 arası
        
        # CVV Üretimi
        cvv = str(random.randint(100, 999))
        
        sonuclar.append(f"**{banka}**: `{taslak}` | **SKT**: `{ay}/{yil}` | **CVV**: `{cvv}`")
            
    return sonuclar

# --- Discord Bot Ayarları ---
intents = discord.Intents.default()
intents.message_content = True 

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def uret(ctx, miktar: int = 12):
    # Üst limit 50 olarak ayarlandı
    if miktar > 50:
        await ctx.send("⚠️ Tek seferde en fazla 50 adet üretebilirsin!")
        return
    
    # Discord mesaj sınırı (2000 karakter) olduğu için 50 taneyi parçalayarak gönderebiliriz
    kartlar = veri_uret(miktar)
    
    cikti = f"✅ **{miktar} GSM SUNAR :**\n\n"
    for kart in kartlar:
        # Mesaj çok uzun olursa bölerek gönder
        if len(cikti) + len(kart) > 1900:
            await ctx.send(cikti)
            cikti = ""
        cikti += kart + "\n"
    
    await ctx.send(cikti)

bot.run('MTQ4MzI1NTY5OTY0NjcwOTkyMA.GqkjDb.pnOq0PQltrbe4psTuxiCYQNqRv14lGoosJC07c')