# Брограф 2.0

## Установка одной командой

В терминале открой папку проекта и выполни команду. Понадобится [Node.js](https://nodejs.org/).

```bash
npx skills add https://github.com/aykyut/brograph --skill brograph
```

Выбери Codex или Claude Code в списке. В новом чате проекта вызови `$brograph` в Codex или `/brograph` в Claude Code, затем отправь `!Инструкция`.

## Установка из ZIP

Распакуй архив в папку проекта. Для Codex открой эту папку в новом чате и введи `$brograph`, затем `!Инструкция`. Скилл находится в `.agents/skills/brograph/`.

В Claude Code скопируй папку `brograph` из `.agents/skills/` в `.claude/skills/` проекта и вызови `/brograph`. Если файловый менеджер скрывает папки с точкой, используй команду из корня распакованного архива:

```sh
mkdir -p .claude/skills
cp -R .agents/skills/brograph .claude/skills/
```

Для проверки изображений подключение генератора не требуется. Чтобы выбрать и подключить агрегатор, начни с `!MCP`. Генерация использует кредиты подключённого аккаунта.
