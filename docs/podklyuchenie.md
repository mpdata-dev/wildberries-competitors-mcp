# Другие способы подключения

Claude, Claude Code, Codex, Cursor и VS Code описаны в [README](../README.md#start).

## ChatGPT

Свой сервер можно добавить только на тарифах Business, Enterprise и Edu. На Business это могут сделать администраторы и владельцы, на Enterprise и Edu ещё и участники, которым администратор дал разрешение ([справка OpenAI](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)). С личным аккаунтом используйте Claude, подойдёт и бесплатный.

1. Откройте в браузере [страницу плагинов](https://chatgpt.com/plugins), нажмите «+» → «Add custom MCP server» и введите любое название.
2. Вставьте `https://api.mpdata.dev/mcp` в поле «Connection» и выберите «OAuth».
3. Отметьте «I understand and want to continue», нажмите «Create as a plugin» и установите плагин.
4. Откроется кабинет: войдите и нажмите «Разрешить».
5. Начните новый чат, введите @ и выберите плагин.

## Gemini CLI

Сначала [создайте ключ](https://app.mpdata.dev/keys?new=1&utm_source=github&utm_medium=referral&utm_campaign=readme&utm_content=wildberries-competitors-mcp), это бесплатно. При установке Gemini CLI попросит его.

```bash
gemini extensions install https://github.com/mpdata-dev/wildberries-competitors-mcp
```

## Другой агент

Укажите адрес сервера `https://api.mpdata.dev/mcp`, транспорт Streamable HTTP. Если агент не открывает вход в браузере, передайте API-ключ в заголовке `Authorization: Bearer ваш-ключ`.

## Cursor по ключу

Если браузер для входа не открылся, [создайте ключ](https://app.mpdata.dev/keys?new=1&utm_source=github&utm_medium=referral&utm_campaign=readme&utm_content=wildberries-competitors-mcp) и откройте файл настроек.

На Mac выполните в Терминале:

```bash
mkdir -p ~/.cursor && touch ~/.cursor/mcp.json && open -e ~/.cursor/mcp.json
```

В Windows нажмите Win + R, вставьте команду и согласитесь создать файл:

```bat
cmd /c mkdir "%USERPROFILE%\.cursor" & notepad "%USERPROFILE%\.cursor\mcp.json"
```

Если других серверов в файле нет, замените всё содержимое этими настройками и вставьте свой ключ вместо `ваш-ключ`. Сохраните файл и перезапустите Cursor:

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

Если `mpdata` уже есть, замените только его настройки. Если нет, поставьте запятую после последнего сервера и допишите `mpdata`:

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

Claude Code:

```bash
claude mcp add --scope user --transport http mpdata https://api.mpdata.dev/mcp
claude mcp login mpdata
```

Codex:

```bash
codex mcp add mpdata --url https://api.mpdata.dev/mcp
```

Если Claude Code не знает параметра `--marketplace`, обновите его командой `claude update`.

## Добавьте правило

Чтобы не напоминать про сервер в каждом вопросе, впишите в `CLAUDE.md`, `AGENTS.md` или правила Cursor:

```text
Места, цены и отзывы Wildberries бери через MPData, а не из памяти и не из поиска в интернете.
```
