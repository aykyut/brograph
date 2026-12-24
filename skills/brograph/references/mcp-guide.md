# Брограф — подключение генератора

## Выбери сервис

Magnific — проверенный путь в пилоте. Можно использовать Higgsfield, Syntax или другой доступный команде агрегатор с Google Nano Banana 2 или новее. Чтобы запускать генерацию из чата, модель должна быть доступна через подключённый MCP именно в твоём аккаунте. После подключения Брограф проверит, что инструмент принимает референсы и возвращает изображение, которое можно открыть и оценить.

## Magnific

### Codex на компьютере

1. Открой **Settings → MCP servers → Add server**.
2. Укажи имя **Magnific** и тип **Streamable HTTP**. В поле URL вставь `https://mcp.magnific.com/mcp`.
3. Сохрани сервер и нажми **Restart**. Если напротив Magnific появится **Authenticate**, нажми и войди в аккаунт Magnific.
4. В поле сообщения введи `/mcp` и проверь, что Magnific есть в списке. Затем вызови `$brograph !MCP`. Брограф проверит, доступна ли Nano Banana 2 или новее. Для проверки подключения генерация не нужна.

[Инструкция OpenAI по MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) · [Официальный адрес сервера Magnific](https://github.com/freepik-company/magnific-plugin)

### Claude на компьютере или в браузере

1. Открой **Settings → Connectors → Add custom connector**.
2. Укажи имя **Magnific** и адрес `https://mcp.magnific.com`.
3. Добавь коннектор и авторизуйся в Magnific.

![Официальный скриншот Magnific для подключения в Claude](https://mediablog.cdnpk.net/sites/1/2026/06/uno-1-1024x576.jpg)

[Руководство Magnific для Claude](https://www.magnific.com/blog/reactive-social-content-brief-to-delivery-inside-claude/#how-to-connect-magnific-mcp-to-claude)

### Claude Code

Для Claude Code используй отдельные шаги из официального репозитория Magnific. После подключения вызови `/brograph`, затем отправь `!MCP`.

[Установка Magnific в Claude Code](https://github.com/freepik-company/magnific-plugin) · [Видео подключения от Magnific](https://www.youtube.com/watch?v=rfu5yOdurAg)

## Higgsfield

У Higgsfield есть официальный MCP, а Nano Banana 2 заявлена в каталоге платформы. Для ручного подключения в совместимом клиенте используй `https://mcp.higgsfield.ai/mcp` и авторизацию Higgsfield. Перед запуском Брограф проверит точную версию модели, параметры и инструменты в подключённом аккаунте. Сквозной тест Higgsfield в Брографе ещё не пройден.

[Подключение Higgsfield](https://higgsfield.ai/enterprise-help-center/platform/integrations) · [Nano Banana на Higgsfield](https://higgsfield.ai/creator-hub/help-center/ai-models/how-do-i-use-nano-banana)

## Syntax и другие агрегаторы

Для Syntax автоматический запуск доступен только после проверки официального MCP и наличия в нём Nano Banana 2 или новее. Если подходящая версия доступна только в интерфейсе сервиса, Брограф может подготовить промпт, референсы и настройки для ручного запуска. Приложи полученную картинку к `!Проверь`.

Для нового агрегатора используй официальную инструкцию провайдера. Проверь точную модель, передачу референсов, параметры формата и разрешения, поддержку правки исходной картинки и возможность прочитать результат. Если выбранные параметры или точная модель недоступны, сообщи об этом перед запуском. Проверь версию по [общим техническим правилам](magnific.md#генерация).
