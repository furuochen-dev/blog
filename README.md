# Furuochen's Blog

## GitHub Pages

推送博客的 `main` 后，GitHub Actions 将博客与
[《廣韻》独立仓库](https://github.com/furuochen-dev/guangyun) 的 `main`
合并发布到 <https://furuochen.com/>。书的入口为
<https://furuochen.com/chinese/guangyun/>，保留原名 HTML 下载、排版 CSS、
纯文本和字体许可。书影和字库由阅读页按需加载。

只更新《廣韻》时，先推送该仓库的 `main`，再触发博客的发布工作流
`gh workflow run pages.yml --repo furuochen-dev/blog`。无需复制文件或提交空改动。

在本地运行 `python3 scripts/build.py _site` 可生成同样的站点文件。
输出目录须尚未创建，默认从 `../guangyun` 读取书稿，可用 `--book` 指定其他路径。

## 本地联调

将 `blog`、`guangyun` 和 `katsuji` 放在同一父目录下。在博客根目录运行
`python3 scripts/preview.py`，打开 <http://127.0.0.1:4188/chinese/>。

如需让同一内网的设备预览，可用 `python3 scripts/preview.py --bind 192.168.1.20`，
将地址替换为本机的局域网 IPv4 地址。默认仅本机可见。

预览时，中文页使用相邻项目的 `katsuji/dist/`，首页链接到
`/chinese/guangyun/`。《廣韻》使用相邻项目已生成的
`廣韻靜嘉堂藏本.html` 和配套资源，保留原书独立排版。
修改博客 HTML 后请重启预览。按 Ctrl+C 停止服务。

这些替换只在临时预览目录中生效。GitHub Pages 仍使用中文页指定的 CDN 版本。
