import discord
from discord import app_commands
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv
from minecraft_client import MinecraftClient
import json
from typing import Optional

load_dotenv()

TOKEN = os.getenv('DISCORD_BOT_TOKEN')
if not TOKEN:
    print("ERROR: DISCORD_BOT_TOKEN not found in environment variables!")
    print("Please set your Discord bot token in the Secrets tab or .env file")
    exit(1)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)
mc_client = None

team_assignments = {
    'red': [],
    'blue': []
}

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is in {len(bot.guilds)} guilds')
    try:
        synced = await bot.tree.sync()
        print(f'Synced {len(synced)} command(s)')
    except Exception as e:
        print(f'Failed to sync commands: {e}')

@bot.tree.command(name="connect", description="Connect the Minecraft bot to Hive server")
async def connect_mc(interaction: discord.Interaction):
    """Connect the Minecraft bot to Hive server"""
    await interaction.response.defer()
    
    global mc_client
    
    if mc_client and mc_client.is_connected:
        await interaction.followup.send("✅ Bot is already connected to Hive!")
        return
    
    try:
        email = os.getenv('MCPE_EMAIL')
        password = os.getenv('MCPE_PASSWORD')
        gamertag = os.getenv('MCPE_GAMERTAG', 'HiveBot')
        
        if not email or not password:
            await interaction.followup.send("❌ Minecraft credentials not found! Please set MCPE_EMAIL and MCPE_PASSWORD in your environment.")
            return
        
        mc_client = MinecraftClient(email, password, gamertag)
        
        await interaction.followup.send("🔄 Connecting to Hive server...")
        
        success = await mc_client.connect()
        
        if success:
            await interaction.followup.send(f"✅ Successfully connected to Hive as **{gamertag}**!")
        else:
            await interaction.followup.send("❌ Failed to connect to Hive. Check console for errors.")
            
    except Exception as e:
        await interaction.followup.send(f"❌ Error connecting: {str(e)}")
        print(f"Connection error: {e}")

@bot.tree.command(name="disconnect", description="Disconnect the Minecraft bot from Hive")
async def disconnect_mc(interaction: discord.Interaction):
    """Disconnect from Hive server"""
    global mc_client
    
    if not mc_client or not mc_client.is_connected:
        await interaction.response.send_message("❌ Bot is not connected!")
        return
    
    await mc_client.disconnect()
    await interaction.response.send_message("✅ Disconnected from Hive server")

@bot.tree.command(name="status", description="Check bot connection status")
async def status(interaction: discord.Interaction):
    """Check the bot's connection status"""
    global mc_client
    
    if not mc_client:
        status_msg = "❌ **Status:** Not initialized"
    elif mc_client.is_connected:
        status_msg = f"✅ **Status:** Connected to Hive\n📍 **Server:** {os.getenv('HIVE_SERVER_IP')}\n🎮 **Gamertag:** {os.getenv('MCPE_GAMERTAG', 'Unknown')}"
    else:
        status_msg = "⚠️ **Status:** Disconnected"
    
    await interaction.response.send_message(status_msg)

@bot.tree.command(name="createcs", description="Create a Treasure Wars 4v4 custom server")
@app_commands.describe(
    game_mode="Game mode (default: Treasure Wars)",
    map_name="Optional map name"
)
async def create_cs(interaction: discord.Interaction, game_mode: str = "Treasure Wars", map_name: Optional[str] = None):
    """Create a custom server for Treasure Wars 4v4"""
    await interaction.response.defer()
    
    global mc_client
    
    if not mc_client or not mc_client.is_connected:
        await interaction.followup.send("❌ Bot is not connected! Use `/connect` first.")
        return
    
    try:
        await interaction.followup.send(f"🔄 Creating {game_mode} 4v4 custom server...")
        
        success = await mc_client.create_custom_server(game_mode, map_name)
        
        if success:
            msg = f"✅ Custom server created!\n🎮 **Mode:** {game_mode}\n👥 **Type:** 4v4"
            if map_name:
                msg += f"\n🗺️ **Map:** {map_name}"
            await interaction.followup.send(msg)
        else:
            await interaction.followup.send("❌ Failed to create custom server. Make sure you have permissions!")
            
    except Exception as e:
        await interaction.followup.send(f"❌ Error: {str(e)}")
        print(f"Create CS error: {e}")

@bot.tree.command(name="loadconfig", description="Load a premade config for the custom server")
@app_commands.describe(
    config_name="Name of the config file to load"
)
async def load_config(interaction: discord.Interaction, config_name: str):
    """Load a premade configuration"""
    await interaction.response.defer()
    
    global mc_client
    
    if not mc_client or not mc_client.is_connected:
        await interaction.followup.send("❌ Bot is not connected! Use `/connect` first.")
        return
    
    try:
        config_path = f"configs/{config_name}.json"
        
        if not os.path.exists(config_path):
            await interaction.followup.send(f"❌ Config file `{config_name}.json` not found in configs folder!")
            return
        
        with open(config_path, 'r') as f:
            config_data = json.load(f)
        
        await interaction.followup.send(f"🔄 Loading config: **{config_name}**...")
        
        success = await mc_client.apply_config(config_data)
        
        if success:
            settings_str = "\n".join([f"• {k}: {v}" for k, v in config_data.items()])
            await interaction.followup.send(f"✅ Config loaded successfully!\n\n**Settings:**\n{settings_str}")
        else:
            await interaction.followup.send("❌ Failed to apply config!")
            
    except Exception as e:
        await interaction.followup.send(f"❌ Error loading config: {str(e)}")
        print(f"Load config error: {e}")

@bot.tree.command(name="assignteam", description="Assign a player to Red or Blue team")
@app_commands.describe(
    player_name="Minecraft player name",
    team="Team color (red or blue)"
)
@app_commands.choices(team=[
    app_commands.Choice(name="Red Team", value="red"),
    app_commands.Choice(name="Blue Team", value="blue")
])
async def assign_team(interaction: discord.Interaction, player_name: str, team: str):
    """Assign a player to a team"""
    await interaction.response.defer()
    
    global mc_client
    
    if not mc_client or not mc_client.is_connected:
        await interaction.followup.send("❌ Bot is not connected! Use `/connect` first.")
        return
    
    try:
        other_team = 'blue' if team == 'red' else 'red'
        
        if player_name in team_assignments[other_team]:
            team_assignments[other_team].remove(player_name)
        
        if player_name not in team_assignments[team]:
            team_assignments[team].append(player_name)
        
        await interaction.followup.send(f"🔄 Assigning **{player_name}** to {team.upper()} team...")
        
        success = await mc_client.assign_player_team(player_name, team)
        
        if success:
            team_emoji = "🔴" if team == "red" else "🔵"
            await interaction.followup.send(f"✅ {team_emoji} **{player_name}** assigned to {team.upper()} team!")
        else:
            await interaction.followup.send(f"⚠️ Team assignment queued. Player will be assigned when they join.")
            
    except Exception as e:
        await interaction.followup.send(f"❌ Error: {str(e)}")
        print(f"Assign team error: {e}")

@bot.tree.command(name="teams", description="View current team assignments")
async def view_teams(interaction: discord.Interaction):
    """View all team assignments"""
    red_players = "\n".join([f"🔴 {p}" for p in team_assignments['red']]) or "No players"
    blue_players = "\n".join([f"🔵 {p}" for p in team_assignments['blue']]) or "No players"
    
    embed = discord.Embed(title="📋 Team Assignments", color=discord.Color.blue())
    embed.add_field(name="Red Team", value=red_players, inline=True)
    embed.add_field(name="Blue Team", value=blue_players, inline=True)
    
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="clearteams", description="Clear all team assignments")
async def clear_teams(interaction: discord.Interaction):
    """Clear all team assignments"""
    global team_assignments
    team_assignments = {'red': [], 'blue': []}
    await interaction.response.send_message("✅ All team assignments cleared!")

@bot.tree.command(name="sendcmd", description="Send a command in Minecraft chat (for advanced users)")
@app_commands.describe(
    command="Command to send in Minecraft"
)
async def send_command(interaction: discord.Interaction, command: str):
    """Send a custom command in Minecraft"""
    await interaction.response.defer()
    
    global mc_client
    
    if not mc_client or not mc_client.is_connected:
        await interaction.followup.send("❌ Bot is not connected! Use `/connect` first.")
        return
    
    try:
        success = await mc_client.send_chat_message(command)
        
        if success:
            await interaction.followup.send(f"✅ Command sent: `{command}`")
        else:
            await interaction.followup.send("❌ Failed to send command")
            
    except Exception as e:
        await interaction.followup.send(f"❌ Error: {str(e)}")

@bot.tree.command(name="help", description="Show all available commands")
async def help_command(interaction: discord.Interaction):
    """Show help information"""
    embed = discord.Embed(
        title="🤖 Hive Custom Server Bot - Help",
        description="Control Hive custom servers from Discord!",
        color=discord.Color.gold()
    )
    
    embed.add_field(
        name="🔌 Connection",
        value="`/connect` - Connect to Hive\n`/disconnect` - Disconnect from Hive\n`/status` - Check connection status",
        inline=False
    )
    
    embed.add_field(
        name="🎮 Server Management",
        value="`/createcs` - Create Treasure Wars 4v4 server\n`/loadconfig <name>` - Load premade config\n`/sendcmd <cmd>` - Send custom command",
        inline=False
    )
    
    embed.add_field(
        name="👥 Team Management",
        value="`/assignteam <player> <red/blue>` - Assign player to team\n`/teams` - View team assignments\n`/clearteams` - Clear all teams",
        inline=False
    )
    
    await interaction.response.send_message(embed=embed)

if __name__ == "__main__":
    print("Starting Hive Custom Server Bot...")
    print("=" * 50)
    bot.run(TOKEN)
