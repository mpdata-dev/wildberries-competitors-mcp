# Подключение в других программах

Claude, Claude Code, Codex, Cursor и VS Code описаны в [README](../README.md#start). Здесь всё остальное.

## ChatGPT

Нужен тариф Business, Enterprise или Edu и, возможно, помощь администратора. На [странице плагинов](https://chatgpt.com/plugins) нажмите «+» → «Add custom MCP server», вставьте `https://api.mpdata.dev/mcp`, выберите «OAuth» и нажмите «Create as a plugin». Установите плагин, войдите в кабинет, а в новом чате введите @ и выберите его.

## Gemini CLI

Сначала [создайте ключ](https://app.mpdata.dev/keys?new=1&utm_source=github&utm_medium=readme&utm_content=wildberries-competitors-mcp), это бесплатно. Выполните в терминале. Установщик спросит ключ и поставит сервер с навыком:

```bash
gemini extensions install https://github.com/mpdata-dev/wildberries-competitors-mcp
```

## Другая программа

В другой программе укажите адрес `https://api.mpdata.dev/mcp`, тип Streamable HTTP. Если браузер для входа не открылся, добавьте заголовок `Authorization: Bearer ваш-ключ`.

## Cursor по ключу

Запасной способ, если браузер для входа не открылся. [Создайте ключ](https://app.mpdata.dev/keys?new=1&utm_source=github&utm_medium=readme&utm_content=wildberries-competitors-mcp) и откройте файл настроек.

На macOS вставьте в «Терминал»:

```bash
mkdir -p ~/.cursor && touch ~/.cursor/mcp.json && open -e ~/.cursor/mcp.json
```

В Windows нажмите Win + R и вставьте:

```bat
cmd /c mkdir "%USERPROFILE%\.cursor" & notepad "%USERPROFILE%\.cursor\mcp.json"
```

Добавьте в файл сервер со своим ключом, сохраните и перезапустите Cursor:

```json
{
  "mcpServers": {
    "mpdata": {
      "url": "https://api.mpdata.dev/mcp",
      "headers": { "Authorization": "Bearer ваш-ключ" }
    }
  }
}
```

<details>
<summary>Если в файле уже есть другой сервер</summary>

Поставьте после него запятую и допишите `mpdata`:

```json
{
  "mcpServers": {
    "другой-сервер": {
      "url": "https://адрес-другого-сервера/mcp"
    },
    "mpdata": {
      "url": "https://api.mpdata.dev/mcp",
      "headers": { "Authorization": "Bearer ваш-ключ" }
    }
  }
}
```

</details>

## Только сервер, без навыка

Claude Code. Чтобы подключить один сервер, выполните в терминале:

```bash
claude mcp add --scope user --transport http mpdata https://api.mpdata.dev/mcp
claude mcp login mpdata
```

Codex. Вход откроется в браузере сам:

```bash
codex mcp add mpdata --url https://api.mpdata.dev/mcp
```

Если Claude Code не знает параметра `--marketplace`, обновите его командой `claude update`.

## Добавьте правило

Чтобы не напоминать про сервер в каждом вопросе, впишите в `CLAUDE.md`, `AGENTS.md` или правила Cursor:

```text
Места, цены и отзывы Wildberries бери через MPData, а не из памяти и не из поиска в интернете.
```
