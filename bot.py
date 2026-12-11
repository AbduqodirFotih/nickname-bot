import re
import secrets
from telegram.ext import CommandHandler
from common import run

def generate(name):
    base=re.sub(r'[^A-Za-z0-9_]','',name)[:16] or 'Nova'
    return [f'{base}_{secrets.randbelow(9900)+100}',f'{secrets.choice(["Neo","Pixel","Bright"])}{base}',f'{base}{secrets.choice(["Wave","Sky","Star"])}']

async def nick(update, context):
    name=' '.join(context.args) or (update.effective_user.first_name if update.effective_user else '')
    await update.effective_message.reply_text('Nickname ideas:\n'+'\n'.join(generate(name)))

if __name__ == '__main__': run([CommandHandler('nick',nick)])
