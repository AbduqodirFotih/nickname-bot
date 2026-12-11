import unittest
from unittest.mock import AsyncMock, MagicMock
import bot

class NickTests(unittest.IsolatedAsyncioTestCase):
    def test_input_is_sanitized(self):
        names=bot.generate('John !@@'); self.assertEqual(len(names),3); self.assertTrue(all('!' not in x and '@' not in x for x in names))
    def test_empty_name_has_fallback(self): self.assertTrue(all('Nova' in name for name in bot.generate('!!!')))
    async def test_nick_command_replies(self):
        u=MagicMock(); u.effective_user.first_name='Ali'; u.effective_message.reply_text=AsyncMock(); c=MagicMock(); c.args=[]
        await bot.nick(u,c); self.assertIn('Ali',u.effective_message.reply_text.await_args.args[0])
