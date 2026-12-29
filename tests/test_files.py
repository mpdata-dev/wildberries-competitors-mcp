"""Файлы подключения согласованы между собой: python3 -m unittest discover tests"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
URL = "https://api.mpdata.dev/mcp"
TOOLS = {
    "search_products", "get_products", "get_variants", "get_prices", "get_other_sellers", "get_reviews",
    "get_questions", "get_documents", "get_sellers", "get_filters", "find_brands_or_sellers", "browse_categories",
}
MANIFESTS = (".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "plugin.json", "gemini-extension.json", "server.json")


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class FilesTest(unittest.TestCase):
    def test_one_version(self):
        self.assertEqual(len({load(path)["version"] for path in MANIFESTS}), 1)

    def test_one_server_with_one_address(self):
        # С меткой в адресе Claude Code считает серверы двух плагинов разными и показывает инструменты дважды.
        servers = {path: load(path)["mcpServers"] for path in (*MANIFESTS[:2], "mcp.json", "gemini-extension.json")}
        servers[".vscode/mcp.json"] = load(".vscode/mcp.json")["servers"]
        for path, found in servers.items():
            with self.subTest(path):
                self.assertEqual(list(found), ["mpdata"])
                server = found["mpdata"]
                self.assertEqual(server.get("url") or server.get("httpUrl"), URL)
        self.assertEqual(load("server.json")["remotes"][0]["url"], URL)

    def test_skill_name_matches_folder_and_plugin(self):
        (skill,) = (ROOT / "skills").glob("*/SKILL.md")
        text = skill.read_text(encoding="utf-8")
        name = re.search(r"^name: (.+)$", text, re.M)[1]
        self.assertEqual(name, skill.parent.name)
        self.assertEqual(name, load("plugin.json")["name"])
        self.assertLessEqual(len(re.search(r'^description: "(.+)"$', text, re.M)[1]), 1024)

    def test_texts_name_only_existing_tools(self):
        for path in (ROOT / "README.md", *(ROOT / "skills").glob("*/SKILL.md")):
            named = set(re.findall(r"`((?:get|find|browse|search)_[a-z_]+)`", path.read_text(encoding="utf-8")))
            self.assertTrue(named)
            self.assertLessEqual(named, TOOLS, path)

    def test_links_to_files_exist(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for link in re.findall(r"""(?:\]\(|src="|srcset=")([^)"#:]+)[)"]""", text):
            self.assertTrue((ROOT / link).exists(), link)

    def test_links_to_sections(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        # Каталоги дописывают к «#якорь» адрес blob/main, и ссылка ведёт на 404.
        self.assertNotRegex(text, r"""(?:\]\(|href=")#""")
        titles = re.findall(r"^#+ (.+)$", text, re.M)
        anchors = {re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-") for title in titles}
        anchors.update(re.findall(r'<a id="([^"]+)"', text))
        links = re.findall(re.escape(load("plugin.json")["repository"]) + r"""#([^)"]+)""", text)
        self.assertTrue(links)
        self.assertLessEqual(set(links), anchors)


if __name__ == "__main__":
    unittest.main()
