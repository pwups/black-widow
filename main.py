import discord
from discord.ext import commands
from discord.ui import View, Button
import random

intents = discord.Intents.default()
intents.message_content = True  # Needed for prefix commands

bot = commands.Bot(command_prefix=".", intents=intents)

# ---------------- Widow Mini-Game ---------------- #

class WidowMissionView(View):
    def __init__(self, player):
        super().__init__(timeout=30)  # 30s timeout
        self.player = player

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        return interaction.user == self.player

    @discord.ui.button(label="⚔️ Attack", style=discord.ButtonStyle.danger)
    async def attack(self, interaction: discord.Interaction, button: Button):
        outcomes = [
            "You charge in and defeat the Hydra agents. **Mission Success!** 🎉",
            "You rushed in but were overwhelmed. **Mission Failed.** ❌"
        ]
        await self._end_mission(interaction, random.choice(outcomes))

    @discord.ui.button(label="🕵️ Stealth", style=discord.ButtonStyle.secondary)
    async def stealth(self, interaction: discord.Interaction, button: Button):
        outcomes = [
            "You slip past undetected and recover intel. **Mission Success!** 🕶️",
            "You were spotted during stealth. **Mission Failed.** 🚨"
        ]
        await self._end_mission(interaction, random.choice(outcomes))

    @discord.ui.button(label="💻 Hack", style=discord.ButtonStyle.primary)
    async def hack(self, interaction: discord.Interaction, button: Button):
        outcomes = [
            "You hacked into Hydra’s system and stole their secrets. **Mission Success!** 💾",
            "The system locked you out. **Mission Failed.** 🔒"
        ]
        await self._end_mission(interaction, random.choice(outcomes))

    async def _end_mission(self, interaction, result):
        embed = discord.Embed(
            title="🕷️ Mission Result",
            description=result,
            color=discord.Color.dark_red()
        )
        await interaction.response.edit_message(embed=embed, view=None)


@bot.command(name="widow")
async def widow(ctx):
    """Start a Black Widow spy mission mini-game"""

    embed = discord.Embed(
        title="🕷️ Black Widow Mission",
        description=(
            "**Mission Briefing:** Hydra agents have been spotted nearby.\n\n"
            "What will you do, agent?"
        ),
        color=discord.Color.red()
    )
    embed.set_thumbnail(url="https://i.imgur.com/2p3g1qR.png")
    embed.set_footer(text=f"Requested by {ctx.author}", icon_url=ctx.author.avatar.url)

    view = WidowMissionView(ctx.author)
    await ctx.send(embed=embed, view=view)

# ---------------- Run the Bot ---------------- #

bot.run("text")
