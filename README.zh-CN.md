# clone-size

**clone 之前，先看看这个仓库有多大。**

刷到一个不错的开源项目，先别急着下：`clone-size` 查一下 GitHub API，
告诉你仓库大概多大（大小分级）、语言占比、手机流量/磁盘空间提示，
还有一条可以直接复制的浅克隆命令（只下最新一版，不下全部历史）。

- 🌐 **网页版（手机友好、免安装）：**
  https://zaoqibushuijiao-ctrl.github.io/clone-size/
- 📖 **详细中文教程：** [TUTORIAL.zh-CN.md](TUTORIAL.zh-CN.md)
- 🇬🇧 **English README:** [README.md](README.md)

```bash
clone-size psf/black --lang zh
clone-size https://github.com/psf/black --lang zh   # 完整链接也可以
clone-size owner/repo --lang zh --format markdown
clone-size --demo --lang zh                          # 离线示例，不联网
```

## 大小分级

| 分级 | 大小 | 建议 |
|---|---|---|
| `tiny` 极小 | < 1 MB | 直接 clone |
| `small` 小 | 1–10 MB | 手机流量也扛得住 |
| `medium` 中等 | 10–100 MB | 建议连 Wi-Fi |
| `large` 大 | 100–500 MB | Wi-Fi + 先看剩余空间，建议浅克隆 |
| `huge` 巨大 | 500 MB 以上 | Wi-Fi、预留几个 GB、浅克隆 |

> ⚠️ 大小来自 GitHub API 的 `size` 字段，单位是 **KB**，而且是**近似值**。
> 实际下载体积会因压缩不同；浅克隆（`--depth 1`）不下历史，通常比完整克隆小很多。

## 安装

需要 Python 3.10+，零依赖（只用标准库）。

```bash
git clone https://github.com/zaoqibushuijiao-ctrl/clone-size.git
cd clone-size
pip install -e .
# 不安装也可以直接跑：
python3 -m clone_size --demo --lang zh
```

## 用法

```bash
clone-size owner/repo --lang zh                    # 中文报告
clone-size owner/repo                              # 英文报告
clone-size https://github.com/owner/repo --lang zh # 完整 URL
clone-size owner/repo --lang zh --format markdown  # Markdown，可贴进笔记
clone-size owner/repo --format json                # JSON，给脚本用
clone-size --demo --lang zh                        # 离线示例
```

未登录调用 GitHub API 约 60 次/小时（每次查询用 2 次请求）。
设置 token 可提高上限：

```bash
export GITHUB_TOKEN=ghp_...   # 只读/公开仓库权限的 token 就够了
clone-size owner/repo --lang zh
```

## 原理

两次 GitHub REST API 请求：`GET /repos/{owner}/{repo}` 拿大小和 stars，
`GET /repos/{owner}/{repo}/languages` 拿各语言字节数，然后本地格式化。
不需要 AI key、不需要账号。网页版是纯 JS 在浏览器里做同样的事。

## 姊妹项目

- [should-i-clone](https://zaoqibushuijiao-ctrl.github.io/should-i-clone/) — 这个仓库适合你 clone 吗？
- [still-alive](https://zaoqibushuijiao-ctrl.github.io/still-alive/)
- [api-bill](https://zaoqibushuijiao-ctrl.github.io/api-bill/)
- [readme-doctor](https://zaoqibushuijiao-ctrl.github.io/readme-doctor/)

## 参与贡献

欢迎 issue 和 PR，见 [CONTRIBUTING.md](CONTRIBUTING.md)。
跑测试：`python3 -m unittest discover -s tests -v`。

## 许可证

MIT © 2026 pei
