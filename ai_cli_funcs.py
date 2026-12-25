"""مولّد تلقائياً — مكتبة ai_cli لـ APL.

مكتبة ai_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ai_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AI_CLI_FUNCS = {
    "مكتبة_بوت_GPT_بوت": "ai_cli.bot.GPTBot",
    "مكتبة_بوت_GPT_بوت_جلب_ميساجيس": "ai_cli.bot.GPTBot.get_messages",
    "مكتبة_بوت_GPT_بوت_سوماريز": "ai_cli.bot.GPTBot.summarize",
    "مكتبة_بوت_GPT_بوت_شاولد_سوماريز": "ai_cli.bot.GPTBot.should_summarize",
    "مكتبة_بوت_GPT_بوت_ينيت_ينف": "ai_cli.bot.GPTBot.init_env",
    "مكتبة_بوت_بارد_بارد_بوت": "ai_cli.bot.bard.BardBot",
    "مكتبة_بوت_بارد_هيدين_برينتس": "ai_cli.bot.bard.HiddenPrints",
    "مكتبة_بوت_بوت": "ai_cli.bot.Bot",
    "مكتبة_بوت_بوت_اسك": "ai_cli.bot.Bot.ask",
    "مكتبة_بوت_بوت_سوماريز": "ai_cli.bot.Bot.summarize",
    "مكتبة_بوت_بوت_شاولد_سوماريز": "ai_cli.bot.Bot.should_summarize",
    "مكتبة_بوت_ترونكات_نص": "ai_cli.bot.truncate_string",
    "مكتبة_بوت_تشات_هيستوري": "ai_cli.bot.ChatHistory",
    "مكتبة_بوت_تشات_هيستوري_كونتينير": "ai_cli.bot.ChatHistoryContainer",
    "مكتبة_بوت_تشات_هيستوري_كونتينير_أضف_انسوير": "ai_cli.bot.ChatHistoryContainer.add_answer",
    "مكتبة_بوت_تشات_هيستوري_كونتينير_أضف_كويستيون": "ai_cli.bot.ChatHistoryContainer.add_question",
    "مكتبة_بوت_تشات_هيستوري_كونتينير_ريسيت": "ai_cli.bot.ChatHistoryContainer.reset",
    "مكتبة_بوت_تشات_هيستوري_وقت_كوست": "ai_cli.bot.ChatHistory.time_cost",
    "مكتبة_بوت_توكين_جلب_توكين_عدد": "ai_cli.bot.token.get_token_count",
    "مكتبة_بوت_جلب_بوت": "ai_cli.bot.get_bot",
    "مكتبة_بوت_جيميني_جيميني_بوت": "ai_cli.bot.gemini.GeminiBot",
    "مكتبة_بوت_جيميني_جيميني_بوت_جلب_ميساجيس": "ai_cli.bot.gemini.GeminiBot.get_messages",
    "مكتبة_جيت_جلب_تشانج_فيليس": "ai_cli.git.get_change_files",
    "مكتبة_جيت_جلب_جيت_روت_مسار": "ai_cli.git.get_git_root_path",
    "مكتبة_جيت_جلب_ملف_ديف": "ai_cli.git.get_file_diff",
    "مكتبة_جيت_كورينت_برانتش": "ai_cli.git.current_branch",
    "مكتبة_جيت_كوميت": "ai_cli.git.commit",
    "مكتبة_جيت_هل_يكسيست_جيت_ريبو": "ai_cli.git.is_exist_git_repo",
    "مكتبة_سيتينج_اقرأ_سيتينج": "ai_cli.setting.read_setting",
    "مكتبة_سيتينج_ساف_سيتينج": "ai_cli.setting.save_setting",
    "مكتبة_سيتينج_سيتينج": "ai_cli.setting.Setting",
    "مكتبة_سيتينج_سيتينج_ضبط": "ai_cli.setting.Setting.set",
    "مكتبة_سيتينج_سيتينج_فروم_قاموس": "ai_cli.setting.Setting.from_dict",
    "مكتبة_سيتينج_سيتينج_فيلد": "ai_cli.setting.SettingField",
    "مكتبة_سيتينج_سيتينج_فيلد_جلب_قيمة": "ai_cli.setting.SettingField.get_value",
    "مكتبة_سيتينج_سيتينج_فيلد_ضبط_قيمة": "ai_cli.setting.SettingField.set_value",
    "مكتبة_سيتينج_ضبط_سيتينج": "ai_cli.setting.set_setting",
    "مكتبة_سيتينج_عرض_سيتينج": "ai_cli.setting.view_setting",
    "مكتبة_كومبريس_ديف_كونتينت": "ai_cli.compress_diff_content",
    "مكتبة_ينيت_تسجيل": "ai_cli.init_logging",
}

AI_CLI_CONSTS = {
}

IMPORT_MODULES = ['ai_cli', 'ai_cli.bot', 'ai_cli.bot.bard', 'ai_cli.bot.gemini', 'ai_cli.bot.token', 'ai_cli.git', 'ai_cli.setting']
IMPORT_CHECK = r"(?<![\w.])(?:ai_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AI_CLI_HELP = [
    "# ai_cli - مكتبة ai_cli للغة APL",
]

_AI_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ai_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AI_CLI_CONSTS:
        return AI_CLI_CONSTS[word]
    if word in AI_CLI_FUNCS:
        return AI_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AI_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AI_CLI_TOKEN.sub(_ai_cli_replace, text)
