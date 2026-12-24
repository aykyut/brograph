![Брограф 2.0 — молодёжный и инвестиционный профили](https://github.com/user-attachments/assets/de2a6258-e889-4b60-b120-610be6d93380)

# Brograph

Скилл для создания, правки и проверки 3D-графики в инвестиционном и молодёжном стилях Сбера.

## 1. Через чат без Node.js

Скопируй сообщение кнопкой справа и отправь его в Codex или Claude Code на компьютере.

```text
Установи Брограф для всех проектов Codex и Claude Code на этом компьютере без Node.js.
Скачай из https://github.com/aykyut/brograph ветку main и скопируй папку skills/brograph целиком
в ~/.agents/skills/brograph и ~/.claude/skills/brograph. Проверь SKILL.md и все вложенные файлы.
Если уже есть локальные правки, сохрани их перед обновлением.
```

Агенту может понадобиться разрешение на скачивание и запись файлов. В новом чате вызови `$brograph` в Codex или `/brograph` в Claude Code и отправь `!Инструкция`. Для подключения генератора отправь `!MCP`.

## 2. Через терминал с Node.js

Если установлен [Node.js](https://nodejs.org/), выполни команду в терминале. Она установит Брограф для всех проектов Codex и Claude Code.

```bash
npx skills add aykyut/brograph --skill brograph -g -a codex claude-code -y
```

Для обновления повтори выбранный способ. Оба загружают текущую версию из ветки `main`.

## 3. Из ZIP

**[Скачать для Codex](https://github.com/aykyut/brograph/releases/latest/download/brograph.zip)** · **[Скачать для Claude](https://github.com/aykyut/brograph/releases/latest/download/brograph-claude.zip)** · [Страница релиза](https://github.com/aykyut/brograph/releases/latest)

[Инструкция по установке](INSTALL.md)

## Попробовать в одном чате

Прикрепи `brograph.zip` к чату в Codex или Claude. Вместе с файлом отправь задачу, например:

> Распакуй архив, прочитай `.agents/skills/brograph/SKILL.md` и примени Брограф. !Создай лампу

## Как установить из архива

### Codex

1. Скачай `brograph.zip` по ссылке выше и распакуй архив.
2. Открой в приложении Codex распакованную папку, где лежит `INSTALL.md`. Внутри неё уже есть скрытая папка `.agents` со скиллом.
3. В новом чате этого проекта отправь `$brograph`, затем `!Инструкция`.

### Claude

В Claude открой **Settings → Plugins → Skills → `Add+` → Create skill → Upload a skill**, выбери `brograph-claude.zip` и проверь, что скилл включён. В новом чате напиши `Брограф, !Инструкция`, чтобы проверить, что Claude его подхватил. [Инструкция Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)


## Что попробовать первым

- Приложи готовую картинку и отправь `!Проверь`, чтобы получить оценку по пяти критериям. Для проверки готовых иллюстраций подключать генератор не нужно.
- Для генерации или правки начни с `!MCP`. Команда поможет подключить генератор и проверить, доступна ли Nano Banana 2. Затем попробуй `!Создай ..., по умолчанию`. Magnific проверен в пилоте. Для Higgsfield, Syntax и других сервисов доступность модели и генерации зависит от подключения.
- После генерации попробуй `!Поправь ...`. Команда `!Сохрани` сохранит выбранную версию.

[Оставить обратную связь в GitHub Issues](https://github.com/aykyut/brograph/issues)
