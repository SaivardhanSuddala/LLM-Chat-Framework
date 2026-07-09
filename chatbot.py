from llms import LLMS
from prompts import Prompts
from history import chatHistory


class chatBot:

    def __init__(self, provider):
        self.bot = LLMS(provider)
        self.prompts = Prompts()
        self.history = chatHistory()

    def chat(self, prompt_name, **kwargs):

        template = self.prompts.diff_prompts[prompt_name]["template"]

        final_prompt = template.format(
            task=kwargs["task"]
        )

        self.history.update({
            "role": "system",
            "content": final_prompt
        })

        self.history.update({
            "role": "user",
            "content": kwargs["task"]
        })

        message = self.bot.generate(self.history.gethistory())

        self.history.update({
            "role": "assistant",
            "content": message
        })

        return message