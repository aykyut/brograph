# Brograph

Скилл для создания, правки и проверки 3D-графики в стиле зелёного банка.

**[Скачать для Codex](https://github.com/aykyut/brograph/releases/latest/download/brograph.zip)** · **[Скачать для Claude](https://github.com/aykyut/brograph/releases/latest/download/brograph-claude.zip)** · [Страница релиза](https://github.com/aykyut/brograph/releases/latest)

## Попробовать в одном чате

Прикрепи `brograph.zip` к чату в Codex или Claude. Вместе с файлом отправь задачу, например:

> Распакуй архив, прочитай `.agents/skills/brograph/SKILL.md` и примени Брограф. !Создай лампу

## Установить и запустить

### Codex

1. Скачай `brograph.zip` по ссылке выше и распакуй архив.
2. Открой в приложении Codex распакованную папку, где лежит `INSTALL.md`. Внутри неё уже есть скрытая папка `.agents` со скиллом.
3. В новом чате этого проекта отправь `$brograph`, затем `!Инструкция`.

### Claude Code

1. Скачай и распакуй тот же архив. Открой терминал в папке, где лежит `INSTALL.md`.
2. Выполни команды, чтобы Claude Code увидел скилл в проекте.
```sh
mkdir -p .claude/skills
cp -R .agents/skills/brograph .claude/skills/
```
3. Запусти Claude Code в этой папке, введи `/brograph`, затем `!Инструкция`.

### Claude в браузере или приложении

В Claude открой **Customize → Skills → `+` → Create skill → Upload a skill**, выбери `brograph-claude.zip` и проверь, что скилл включён. В новом чате напиши `Брограф, !Инструкция`, чтобы проверить, что Claude его подхватил. [Инструкция Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)


## Что попробовать первым

- Приложи готовую картинку и отправь `!Проверь`, чтобы получить оценку по пяти критериям. Для проверки и поиска готовых иллюстраций подключать генератор не нужно.
- Для генерации или правки начни с `!MCP`. Команда поможет подключить генератор и проверить, доступна ли Nano Banana 2. Затем попробуй `!Создай ..., по умолчанию`. Magnific проверен в пилоте. Для Higgsfield, Syntax и других сервисов доступность модели и генерации зависит от подключения.
- После генерации попробуй `!Поправь ...`. Команда `!Сохрани` сохранит выбранную версию.

[Оставить обратную связь в GitHub Issues](https://github.com/aykyut/brograph/issues)
