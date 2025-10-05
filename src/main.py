import discord;
TOKEN = 'SOME BS'

# Create a client (bot) instance
intents = discord.Intents.default()
intents.message_content = True # Needed if you enabled the intent in the Portal
client = discord.Client(intents=intents)

@client.event
async def on_member_join(member):
    # Retrieve the configured role ID
    role_id = 123456789012345678  # Example role ID
    
    # Get the role object from the guild's roles
    role = member.guild.get_role(role_id) 
    
    # Assign the role
    if role:
        await member.add_roles(role)

@client.event
async def on_raw_reaction_add(payload):
    # Lookup in your config/database
    if payload.message_id == CONFIG_ROLE_MESSAGE_ID:
        
        # Get the guild and member objects
        guild = client.get_guild(payload.guild_id)
        member = guild.get_member(payload.user_id)
        
        # Check the emoji against your role map
        role_to_assign_id = role_map.get(str(payload.emoji))
        
        if role_to_assign_id and member:
            role = guild.get_role(role_to_assign_id)
            await member.add_roles(role)

client.run(TOKEN);
