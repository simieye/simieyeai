# Simieye AI 太极系统 — 原型

本仓库包含一个静态原型页面：`index.html`。

## 本地开发

- 启动简单服务器：
  - Python 内置：`python3 -m http.server 5173 --bind 127.0.0.1`
  - 自动刷新（需要先安装）：
    - 安装：`python3 -m pip install --user livereload`
    - 运行：
      ```bash
      /Library/Developer/CommandLineTools/usr/bin/python3 - << 'PY'
      from livereload import Server
      server = Server()
      server.watch('index.html')
      server.serve(root='.', host='127.0.0.1', port=5174, open_url_delay=0.5)
      PY
      ```

## 部署（GitHub Pages）

- 已配置 `.github/workflows/pages.yml`，推送到 `main` 分支即自动部署。
- 首次需要在 GitHub 仓库 Settings → Pages 中启用 Pages 并选择 "GitHub Actions" 作为 Source。 