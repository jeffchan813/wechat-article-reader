---
name: wechat-article-reader
license: MIT
github: https://github.com/jeffchan813/wechat-article-reader
description: >
  获取微信公众号文章内容的技能。使用 curl 模拟浏览器请求 + 正则表达式提取正文，绕过微信的反爬机制。
  触发场景：用户分享微信公众号文章链接，需要获取文章内容、摘要或关键信息。
  技术原理：微信的"反爬"主要是防"看"而不是防"拿"，正文数据就在 HTML 源码的 js_content 标签里。
metadata:
  author: 阿曼 (基于姐夫大大的方法)
  version: "1.0.0"
  created: 2026-03-26
  repository: https://github.com/jeffchan813/wechat-article-reader
---

# WeChat Article Reader Skill

## 功能说明

本技能使用 curl 模拟浏览器请求 + 正则表达式提取的方法，获取微信公众号文章的完整内容。无需安装浏览器或复杂依赖，快速高效。

## 技术原理

微信的"反爬"机制：
- 正文数据就在 HTML 源码的 `js_content` 标签里
- 只是用 JavaScript 控制了"显示"
- 通过 curl 带上浏览器伪装头信息，可以直接获取原始 HTML
- 用正则表达式提取 `js_content` 标签内容，去掉 HTML 标签即可得到纯文本

## 使用方法

### 1. 直接使用 Python 脚本

```bash
# 获取文章内容并显示摘要
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID"

# 获取文章内容并保存到文件
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --output article.txt

# 只获取摘要（前500字符）
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --summary

# 获取文章中的图片链接
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --images
```

### 2. 在对话中使用

当用户分享微信公众号文章链接时，技能会自动触发：

```
用户：https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA 这个文章说什么

助手：正在获取文章内容...
[使用 wechat-article-reader 技能获取内容]
[提供文章摘要和关键信息]
```

## 脚本说明

### 主脚本：get_wechat_article.py
- 功能：获取微信公众号文章内容
- 参数：
  - `url`: 微信公众号文章链接（必需）
  - `--output FILE`: 保存到文件
  - `--summary`: 只显示摘要
  - `--images`: 提取图片链接
  - `--full`: 显示完整内容
  - `--html`: 保存原始 HTML

### 辅助脚本：extract_content.py
- 功能：从 HTML 文件提取内容
- 使用：`python3 extract_content.py article.html`

## 依赖要求

- **curl**: 命令行下载工具（系统自带）
- **Python 3.6+**: 脚本运行环境
- **re 模块**: Python 标准库，无需额外安装

## 验证示例

已成功获取的文章：
- 《AI 编码工具的底层架构：Cursor 是怎么给你补全代码的》
  - URL: https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA
  - 获取结果：✅ 成功提取 15,908 字符内容

## 工作原理详解

### 第一步：curl 模拟浏览器请求
```bash
curl -s -L \
  -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" \
  -H "Accept-Language: zh-CN,zh;q=0.9" \
  -H "Referer: https://mp.weixin.qq.com/" \
  "文章链接" -o article.html
```

### 第二步：正则表达式提取
```python
import re

with open('article.html', 'r') as f:
    html = f.read()

# 提取 js_content 标签内容
match = re.search(r'id="js_content"[^>]*>(.*?)</div>\s*<script', html, re.DOTALL)
if match:
    content = match.group(1)
    # 去掉 HTML 标签
    text = re.sub(r'<[^>]+>', '\n', content)
    text = re.sub(r'\n{3,}', '\n\n', text).strip()
```

### 第三步：内容处理
- 清理空白字符
- 提取图片链接
- 生成摘要
- 格式化输出

## 故障排除

### 常见问题

1. **获取不到内容**
   - 检查网络连接
   - 确认链接是否正确
   - 尝试更换 User-Agent

2. **内容不完整**
   - 可能是正则表达式匹配问题
   - 尝试使用备用匹配模式
   - 检查 HTML 文件是否完整

3. **访问被拒绝**
   - 微信可能更新了反爬策略
   - 尝试添加更多请求头
   - 考虑使用代理

### 调试模式
```bash
# 保存原始 HTML 用于调试
python3 get_wechat_article.py "文章链接" --html debug.html

# 查看详细日志
python3 get_wechat_article.py "文章链接" --verbose
```

## 性能特点

- **快速**: 整个过程不到 3 秒
- **轻量**: 无需浏览器，节省资源
- **可靠**: 基于已验证的技术原理
- **灵活**: 支持多种输出格式

## 与其他方案的对比

| 方案 | 需要浏览器 | 速度 | 资源占用 | 可靠性 |
|------|------------|------|----------|--------|
| **本技能 (curl+正则)** | ❌ 不需要 | ⚡ 极快 | 🪶 极轻 | ✅ 高 |
| Playwright 无头浏览器 | ✅ 需要 | 🐢 较慢 | 🐘 较重 | ✅ 高 |
| 普通网页解析库 | ❌ 不需要 | ⚡ 快 | 🪶 轻 | ❌ 低 |

## 扩展功能

### 1. 图片提取
自动提取文章中的图片链接，方便获取关键图片。

### 2. 摘要生成
自动生成文章摘要，快速了解核心内容。

### 3. 批量处理
支持批量处理多个文章链接。

### 4. 定时监控
监控特定公众号的新文章。

## 更新日志

### v1.0.0 (2026-03-26)
- 初始版本发布
- 基于姐夫大大的 curl + 正则方法
- 已验证可获取《AI 编码工具的底层架构》文章
- 提供完整的技能框架

## 致谢

- **姐夫大大**: 提供了核心的技术思路和方法
- **微信公众号**: 虽然反爬但数据可获取 😄
- **开源社区**: 提供了丰富的技术参考

## 许可证

MIT License - 详见 LICENSE 文件

---
*技能创建时间: 2026年3月26日 00:13*
*创建者: 阿曼*