import discord
from discord.ext import commands

class Purge(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='purge_inactive', help='Purges inactive members from the server.')
    @commands.has_permissions(kick_members=True)
    async def purge_inactive(self, ctx, days: int = 30):
        """Purges members who haven't been active in the server for a specified number of days.
        Requires kick_members permission.
        """

        cutoff = discord.utils.utcnow() - timedelta(days=days)
        members_to_kick = []

        for member in ctx.guild.members:
            if member.joined_at > cutoff:
                continue
            if member.status != discord.Status.offline:
                continue
            
            # Check if the member has sent any messages recently (last 7 days)
            recent_messages = await ctx.channel.history(limit=500).flatten()  # Adjusted limit
            member_messages = [msg for msg in recent_messages if msg.author == member]
            
            if not member_messages:
               members_to_kick.append(member)

        num_kicked = 0
        for member in members_to_kick:
            try:
              await member.kick(reason=f'Inactive for {days} days.')
              num_kicked += 1
            except discord.errors.Forbidden:
              await ctx.send(f'Could not kick {member.name}. Insufficient permissions.')
            except discord.errors.HTTPException as e:
              await ctx.send(f'Failed to kick {member.name} due to an HTTP error: {e}')

        await ctx.send(f'Purged {num_kicked} inactive members. Please note that this action is irreversible.')

    @commands.command(name='message_summary', help='Creates a summary of the messages in the channel.')
    @commands.has_permissions(manage_messages=True)
    async def message_summary(self, ctx, limit: int = 100):
        """Creates a summary of the messages in the channel.
        Requires manage_messages permission.
        """
        messages = []
        async for message in ctx.channel.history(limit=limit):
            messages.append(f'{message.author.name}: {message.content}')

        messages.reverse()
        summary = '\n'.join(messages)

        if len(summary) > 1900:
            summary = summary[:1900] + '... (truncated)'

        await ctx.send(f'Message summary (last {limit} messages):\n```{summary}```')


async def setup(bot):
    await bot.add_cog(Purge(bot))

from datetime import timedelta