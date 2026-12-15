# clone-size 中文教程

**clone 之前，先看看这个仓库有多大。**

刷到一个开源项目想试试，但不知道它有多大：会不会吃掉一大截手机流量？
手机/电脑空间快满了还装得下吗？语言构成是什么样的？
`clone-size` 一次查询就告诉你：仓库大小（分级）、语言占比、
手机流量/空间提示，以及一条可以直接复制的浅克隆命令。

> ⚠️ 先说清一个重要细节：大小来自 GitHub API 的 `size` 字段，
> 单位是 **KB**，而且是**近似值**。实际 clone 下载的体积会因压缩不同，
> 浅克隆（`--depth 1`）因为不下历史，通常比完整克隆小很多。
> 所以这个数字适合做「大概多大、要不要连 Wi-Fi」的判断，不是精确字节数。

---

## 一、网页版用法（最简单，手机就能用）

打开网页版：

**https://zaoqibushuijiao-ctrl.github.io/clone-size/**

1. 在输入框里粘贴仓库：可以是 `owner/repo`（如 `psf/black`），
   也可以是完整链接（如 `https://github.com/psf/black`）。
2. 点「查一下」。
3. 页面会显示：大小和分级、stars、语言占比条、手机流量/空间提示，
   以及浅克隆命令（点按钮可复制）。

网页版是纯 JS，直接在你的浏览器里调用 GitHub 公开 API，
不经过任何服务器，不需要登录。也可以用 `?repo=owner/repo`
把查询结果做成链接分享。

**注意限流**：未登录调用 GitHub API 约 60 次/小时（每次查询用 2 次请求，
也就是每小时大约能查 30 个仓库）。如果提示限流，等一会儿再试，
或者用下面的命令行版并设置 token。

---

## 二、安装（命令行版）

需要 **Python 3.10 或更高版本**，零依赖（只用 Python 标准库）。

```bash
git clone https://github.com/zaoqibushuijiao-ctrl/clone-size.git
cd clone-size
pip install -e .
```

安装后就有 `clone-size` 命令了。不想安装也可以在项目目录里直接跑：

```bash
python3 -m clone_size --demo --lang zh
```

先跑一次离线示例确认能用（不联网、用的是内置示例数据）：

```bash
clone-size --demo --lang zh
```

---

## 三、基本用法

```bash
# 查一个仓库（中文报告）
clone-size psf/black --lang zh

# 完整 GitHub 链接也可以
clone-size https://github.com/psf/black --lang zh

# 英文报告（默认）
clone-size psf/black

# Markdown 格式，方便贴进笔记或 issue
clone-size psf/black --lang zh --format markdown

# JSON 格式，给脚本/自动化用
clone-size psf/black --format json

# 离线示例（不联网）
clone-size --demo --lang zh

# 看版本 / 帮助
clone-size --version
clone-size --help
```

参数一览：

| 参数 | 说明 |
|---|---|
| `repo` | `owner/repo` 或完整 GitHub URL（也支持 `git@github.com:owner/repo.git`） |
| `--lang zh\|en` | 报告语言，默认 `en` |
| `--format text\|markdown\|json` | 输出格式，默认 `text` |
| `--demo` | 用内置示例数据离线运行，不调用 API |
| `--version` | 显示版本 |

报告里包含：仓库名和简介、大小（近似值）+ 分级、stars/forks、
手机流量/空间提示、语言占比（按各语言字节数计算）、
浅克隆和完整克隆两条命令。

---

## 四、大小分级说明

| 分级 | 大小 | 建议 |
|---|---|---|
| `tiny` 极小 | < 1 MB | 手机流量和磁盘都几乎无感，直接 clone |
| `small` 小 | 1–10 MB | 手机流量也扛得住，磁盘占用很小 |
| `medium` 中等 | 10–100 MB | 建议连 Wi-Fi；空间快满时先看一眼剩余空间 |
| `large` 大 | 100–500 MB | 用 Wi-Fi，先确认剩余磁盘空间，强烈建议浅克隆 |
| `huge` 巨大 | 500 MB 以上 | 不要用手机流量；Wi-Fi + 预留几个 GB + 浅克隆 |

记住这是**近似值**：GitHub 的 `size` 字段单位是 KB、本身就是估算，
实际下载量还受压缩影响。分级的用途是快速判断「要不要连 Wi-Fi、
空间够不够、要不要浅克隆」，不是精确计量。

**语言占比**按 GitHub languages API 返回的各语言**字节数**计算
（只统计被识别为代码的语言，不含图片、数据文件等），
适合快速判断「这个项目主要用什么语言写的」。

---

## 五、浅克隆（省流量、省空间的关键一招）

普通 `git clone` 会下载仓库的**全部历史**。如果你只是想看/用最新版代码，
浅克隆只下最新一版快照，通常小很多、快很多：

```bash
git clone --depth 1 https://github.com/owner/repo.git
```

报告里已经帮你把这条命令拼好了，直接复制即可。

浅克隆的取舍：

- ✅ 下载小、速度快，适合试用、看代码、跑起来玩。
- ⚠️ 没有完整历史：不能 `git log` 翻旧提交、不能切到旧版本。
- 需要历史时可以后补：`git fetch --unshallow`（会把历史补全下载）。
- 如果之后要给项目提 PR，建议完整克隆，或者至少
  `git fetch --depth=100` 之类加深一点。

---

## 六、API 限流与 GITHUB_TOKEN

`clone-size` 每次查询调用 2 次 GitHub API
（仓库信息 + 语言统计）。未登录时 GitHub 允许约 **60 次/小时**，
也就是每小时大约查 30 个仓库，日常偶尔查完全够用。

查得多（比如批量脚本）可以设置 token 提高上限
（登录后通常是 5000 次/小时）：

1. 在 GitHub 生成一个 Personal Access Token
   （Settings → Developer settings → Personal access tokens），
   只读/公开仓库权限就够了，不要给多余权限。
2. 设置环境变量后运行：

```bash
export GITHUB_TOKEN=ghp_你的token
clone-size psf/black --lang zh
```

注意：token 相当于密码，不要写进代码、不要发到公开场合；
用环境变量传入即可，工具本身不会保存它。

网页版无法设置 token（也不应该把 token 填进网页），
限流时等一会儿或改用命令行版。

---

## 七、常见问题

**Q：查出来的大小和我 clone 下来的文件夹大小对不上？**
正常。GitHub `size` 是 KB 单位的近似值；clone 时有压缩，
浅克隆还跳过历史，解压后的工作区大小又是另一回事。
它适合判断量级，不适合对账。

**Q：提示「找不到仓库」？**
仓库不存在、名字拼错，或者是私有仓库（未设置 token 时查不到私有仓库；
设置有权限的 `GITHUB_TOKEN` 后可以查你有权限的私有仓库）。

**Q：提示 API 限流？**
未登录约 60 次/小时。等一会儿再试，或设置 `GITHUB_TOKEN`（见第六节）。

**Q：语言占比里为什么没有我看到的某种文件？**
GitHub languages 只统计被识别为编程/标记语言的代码字节数，
图片、二进制、数据文件等不计入；占比是代码构成，不是仓库体积构成。

**Q：只有手机、没有电脑，能用吗？**
能，用网页版就行：
https://zaoqibushuijiao-ctrl.github.io/clone-size/
查完大小再决定要不要在电脑上 clone，或者先收藏。

**Q：它会上传我的数据吗？**
不会。命令行版只向 GitHub API 发查询请求；网页版在浏览器里直接调
GitHub 公开 API。没有账号、没有统计、没有第三方服务器。

---

## 姊妹项目

- [should-i-clone](https://zaoqibushuijiao-ctrl.github.io/should-i-clone/) — 这个仓库适合你 clone 吗？
- [still-alive](https://zaoqibushuijiao-ctrl.github.io/still-alive/)
- [api-bill](https://zaoqibushuijiao-ctrl.github.io/api-bill/)
- [readme-doctor](https://zaoqibushuijiao-ctrl.github.io/readme-doctor/)

源码与反馈：https://github.com/zaoqibushuijiao-ctrl/clone-size
许可证：MIT © 2026 pei
