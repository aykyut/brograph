![Брограф 2.0 — молодёжный и инвестиционный профили](https://github.com/user-attachments/assets/de2a6258-e889-4b60-b120-610be6d93380)

# Brograph

Брограф создаёт, редактирует и проверяет 3D-иллюстрации в двух стилях Сбера — инвестиционном и молодёжном.

## 1. Установка в одно действие

Скопируй команду и вставь её в чат с агентом в Codex или Claude Code.

```bash
npx skills add aykyut/brograph --skill brograph -g -a codex claude-code -y
```

## 2. Установка по ссылке

Если агент не нашёл `npx`, отправь ему это сообщение.

```text
Установи Брограф из https://github.com/aykyut/brograph для всех проектов Codex и Claude Code.
Скопируй skills/brograph из ветки main целиком в ~/.agents/skills/brograph и ~/.claude/skills/brograph.
Сохрани локальные правки и проверь, что все файлы на месте.
```

Оба способа устанавливают последнюю версию из `main` для всех проектов. Чтобы обновиться, повтори установку.

## 3. Из ZIP

**[Скачать для Codex](https://github.com/aykyut/brograph/releases/latest/download/brograph.zip)** · **[Скачать для Claude](https://github.com/aykyut/brograph/releases/latest/download/brograph-claude.zip)** · [Инструкция](INSTALL.md)

Распакуй архив для Codex и открой в приложении папку с `INSTALL.md` как проект. В Claude загрузи ZIP в [Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## С чего начать

В новом чате вызови `$brograph` в Codex или `/brograph` в Claude Code. Напиши `!Инструкция`, чтобы посмотреть все команды.

- **Проверить картинку.** Прикрепи её и напиши `!Проверь`. Брограф оценит работу по пяти критериям. Генератор не нужен.
- **Создать иллюстрацию.** Подключи генератор через `!MCP` и попробуй `!Создай лампу`.
- **Внести правки.** Например, `!Поправь — сделай свет мягче`. Сохрани результат командой `!Сохрани`.

[Что нового](https://github.com/aykyut/brograph/releases/latest) · [Сообщить об ошибке или предложить идею](https://github.com/aykyut/brograph/issues)
