import discord
from discord.ext import commands
import json
import os

bot = commands.Bot(command_prefix="/", intents=discord.Intents.all())

DATA_FILE = "homework.json"


def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            # If the file is empty or corrupted, reset it
            return []
    else:
        return []


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")


@bot.command()
async def addhw(ctx, subject, date, *, details=None):
    if not ctx.message.attachments:
        await ctx.send("⚠️ Please attach a homework image!")
        return

    image_url = ctx.message.attachments[0].url
    data = load_data()

    data.append({
        "subject": subject.lower(),
        "date": date,
        "details": details,
        "image": image_url,
        "author": str(ctx.author),
    })

    save_data(data)
    await ctx.send(f"✅ Homework added for **{subject}** on {date}!")


@bot.command()
async def gethw(ctx, subject=None, date=None):
    data = load_data()
    results = [
        hw for hw in data
        if (not subject or hw["subject"] == subject.lower()) and (
            not date or hw["date"] == date)
    ]

    if not results:
        await ctx.send("❌ No homework found for that subject/date.")
        return

    for hw in results:
        embed = discord.Embed(
            title=f"📘 {hw['subject'].title()} – {hw['date']}",
            description=hw['details'],
            color=discord.Color.blue())
        embed.set_image(url=hw['image'])
        embed.set_footer(text=f"Added by {hw['author']}")
        await ctx.send(embed=embed)


bot.run(
    "MTQzODUyMDMzNTIwODE1MzE0OA.GgthvS.S24mdGCmP5UQv1Nk1pjGYEzt9UT4F28RSjdeg0")
