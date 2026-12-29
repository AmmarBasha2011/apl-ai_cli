Last updated: 2026-12-25

# مكتبة ai_cli للغة APL

مكتبة ai_cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ai_cli`.

## التثبيت

```
عمار مكتبة تحميل ai_cli
```

أو من داخل مشروعك:

```apl
استورد ai_cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ai_cli`، فلازم تكون متسطبة:

```
pip install py-ai-cli
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 40، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_بوت_GPT_بوت` | `ai_cli.bot.GPTBot` | دالة |
| `مكتبة_بوت_GPT_بوت_جلب_ميساجيس` | `ai_cli.bot.GPTBot.get_messages` | دالة |
| `مكتبة_بوت_GPT_بوت_سوماريز` | `ai_cli.bot.GPTBot.summarize` | دالة |
| `مكتبة_بوت_GPT_بوت_شاولد_سوماريز` | `ai_cli.bot.GPTBot.should_summarize` | دالة |
| `مكتبة_بوت_GPT_بوت_ينيت_ينف` | `ai_cli.bot.GPTBot.init_env` | دالة |
| `مكتبة_بوت_بارد_بارد_بوت` | `ai_cli.bot.bard.BardBot` | دالة |
| `مكتبة_بوت_بارد_هيدين_برينتس` | `ai_cli.bot.bard.HiddenPrints` | دالة |
| `مكتبة_بوت_بوت` | `ai_cli.bot.Bot` | دالة |
| `مكتبة_بوت_بوت_اسك` | `ai_cli.bot.Bot.ask` | دالة |
| `مكتبة_بوت_بوت_سوماريز` | `ai_cli.bot.Bot.summarize` | دالة |
| `مكتبة_بوت_بوت_شاولد_سوماريز` | `ai_cli.bot.Bot.should_summarize` | دالة |
| `مكتبة_بوت_ترونكات_نص` | `ai_cli.bot.truncate_string` | دالة |
| `مكتبة_بوت_تشات_هيستوري` | `ai_cli.bot.ChatHistory` | دالة |
| `مكتبة_بوت_تشات_هيستوري_كونتينير` | `ai_cli.bot.ChatHistoryContainer` | دالة |
| `مكتبة_بوت_تشات_هيستوري_كونتينير_أضف_انسوير` | `ai_cli.bot.ChatHistoryContainer.add_answer` | دالة |
| `مكتبة_بوت_تشات_هيستوري_كونتينير_أضف_كويستيون` | `ai_cli.bot.ChatHistoryContainer.add_question` | دالة |
| `مكتبة_بوت_تشات_هيستوري_كونتينير_ريسيت` | `ai_cli.bot.ChatHistoryContainer.reset` | دالة |
| `مكتبة_بوت_تشات_هيستوري_وقت_كوست` | `ai_cli.bot.ChatHistory.time_cost` | دالة |
| `مكتبة_بوت_توكين_جلب_توكين_عدد` | `ai_cli.bot.token.get_token_count` | دالة |
| `مكتبة_بوت_جلب_بوت` | `ai_cli.bot.get_bot` | دالة |
| `مكتبة_بوت_جيميني_جيميني_بوت` | `ai_cli.bot.gemini.GeminiBot` | دالة |
| `مكتبة_بوت_جيميني_جيميني_بوت_جلب_ميساجيس` | `ai_cli.bot.gemini.GeminiBot.get_messages` | دالة |
| `مكتبة_جيت_جلب_تشانج_فيليس` | `ai_cli.git.get_change_files` | دالة |
| `مكتبة_جيت_جلب_جيت_روت_مسار` | `ai_cli.git.get_git_root_path` | دالة |
| `مكتبة_جيت_جلب_ملف_ديف` | `ai_cli.git.get_file_diff` | دالة |
| `مكتبة_جيت_كورينت_برانتش` | `ai_cli.git.current_branch` | دالة |
| `مكتبة_جيت_كوميت` | `ai_cli.git.commit` | دالة |
| `مكتبة_جيت_هل_يكسيست_جيت_ريبو` | `ai_cli.git.is_exist_git_repo` | دالة |
| `مكتبة_سيتينج_اقرأ_سيتينج` | `ai_cli.setting.read_setting` | دالة |
| `مكتبة_سيتينج_ساف_سيتينج` | `ai_cli.setting.save_setting` | دالة |
| `مكتبة_سيتينج_سيتينج` | `ai_cli.setting.Setting` | دالة |
| `مكتبة_سيتينج_سيتينج_ضبط` | `ai_cli.setting.Setting.set` | دالة |
| `مكتبة_سيتينج_سيتينج_فروم_قاموس` | `ai_cli.setting.Setting.from_dict` | دالة |
| `مكتبة_سيتينج_سيتينج_فيلد` | `ai_cli.setting.SettingField` | دالة |
| `مكتبة_سيتينج_سيتينج_فيلد_جلب_قيمة` | `ai_cli.setting.SettingField.get_value` | دالة |
| `مكتبة_سيتينج_سيتينج_فيلد_ضبط_قيمة` | `ai_cli.setting.SettingField.set_value` | دالة |
| `مكتبة_سيتينج_ضبط_سيتينج` | `ai_cli.setting.set_setting` | دالة |
| `مكتبة_سيتينج_عرض_سيتينج` | `ai_cli.setting.view_setting` | دالة |
| `مكتبة_كومبريس_ديف_كونتينت` | `ai_cli.compress_diff_content` | دالة |
| `مكتبة_ينيت_تسجيل` | `ai_cli.init_logging` | دالة |
