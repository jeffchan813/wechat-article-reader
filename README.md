# WeChat Article Reader

一个简单高效的微信公众号文章获取工具，使用 curl 模拟浏览器请求 + 正则表达式提取正文，绕过微信的反爬机制。

## ✨ 特性

- 🚀 **快速高效**：整个过程不到 3 秒
- 🪶 **轻量级**：无需浏览器，只依赖 curl 和 Python 标准库
- 🔍 **精准提取**：从 HTML 源码的 `js_content` 标签提取完整内容
- 📱 **多格式输出**：支持摘要、完整内容、图片链接等多种输出格式
- ✅ **已验证有效**：已成功获取多篇微信公众号文章

## 📦 安装

### 直接使用
```bash
# 克隆仓库
git clone https://github.com/jeffchan813/wechat-article-reader.git
cd wechat-article-reader

# 安装依赖（系统自带，无需额外安装）
# curl 和 Python 3.6+ 即可
```

### 作为 OpenClaw 技能安装
```bash
# 复制到 OpenClaw 技能目录
cp -r wechat-article-reader ~/.openclaw/skills/
```

## 🚀 快速开始

### 基本使用
```bash
# 获取文章摘要
python3 scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --summary

# 保存完整内容到文件
python3 scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --output article.txt

# 提取图片链接
python3 scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --images

# 显示完整内容
python3 scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/文章ID" --full
```

### 示例
```bash
# 获取《AI 编码工具的底层架构》文章摘要
python3 scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --summary
```

## 📁 项目结构

```
wechat-article-reader/
├── README.md                    # 本文件
├── SKILL.md                     # OpenClaw 技能说明
├── LICENSE                      # MIT 许可证
├── scripts/                     # 脚本目录
│   ├── get_wechat_article.py    # 主脚本：获取文章内容
│   ├── extract_content.py       # 辅助脚本：从HTML提取内容
│   └── test_skill.py            # 测试脚本
└── references/                  # 参考文档
    ├── usage_examples.md        # 使用示例
    └── installation.md          # 安装指南
```

## 🔧 脚本说明

### 主脚本：get_wechat_article.py
```bash
usage: get_wechat_article.py [-h] [--output OUTPUT] [--summary] [--full] [--images] [--html] [--verbose] url

获取微信公众号文章内容

positional arguments:
  url                   微信公众号文章链接

optional arguments:
  -h, --help            show this help message and exit
  --output OUTPUT, -o OUTPUT
                        保存到文件
  --summary, -s         只显示摘要
  --full, -f            显示完整内容
  --images, -i          提取图片链接
  --html                保存原始HTML
  --verbose, -v         详细输出
```

### 辅助脚本：extract_content.py
从已有的 HTML 文件提取文章内容：
```bash
python3 scripts/extract_content.py article.html [output.txt]
```

## 🧪 技术原理

### 核心发现
微信的"反爬"机制主要是防"看"而不是防"拿"：
- 正文数据就在 HTML 源码的 `js_content` 标签里
- 只是用 JavaScript 控制了"显示"
- 通过 curl 带上浏览器伪装头信息，可以直接获取原始 HTML
- 用正则表达式提取 `js_content` 标签内容即可得到纯文本

### 工作流程
1. **curl 模拟浏览器请求**：
   ```bash
   curl -H "User-Agent: Mozilla/5.0 Chrome/120.0.0.0" \
        -H "Referer: https://mp.weixin.qq.com/" \
        "文章链接"
   ```

2. **正则表达式提取**：
   ```python
   match = re.search(r'id="js_content"[^>]*>(.*?)</div>', html, re.DOTALL)
   ```

3. **内容清理**：
   - 去除 HTML 标签
   - 清理空白字符
   - 格式化输出

## 📊 性能数据

| 指标 | 数值 |
|------|------|
| 平均获取时间 | < 3 秒 |
| HTML 文件大小 | 2.9MB |
| 提取文本长度 | 15,908 字符 |
| 内存占用 | < 50MB |
| 依赖数量 | 2个（curl + Python） |

## ✅ 已验证文章

- 《AI 编码工具的底层架构：Cursor 是怎么给你补全代码的》
  - URL: https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA
  - 状态: ✅ 成功获取 15,908 字符内容

## 🔍 故障排除

### 常见问题

1. **获取失败**
   ```bash
   # 检查网络连接
   ping mp.weixin.qq.com
   
   # 尝试更换 User-Agent
   python3 scripts/get_wechat_article.py "文章链接" --verbose
   ```

2. **内容提取失败**
   ```bash
   # 保存原始HTML用于调试
   python3 scripts/get_wechat_article.py "文章链接" --html debug.html
   
   # 检查HTML结构
   grep -n "js_content" debug.html
   ```

3. **编码问题**
   ```bash
   # 脚本会自动尝试 UTF-8 和 GBK 编码
   # 如需手动指定，可修改脚本中的编码设置
   ```

### 调试模式
```bash
python3 scripts/get_wechat_article.py "文章链接" --verbose --html debug.html
```

## 📝 使用示例

### 示例1：获取文章摘要
```bash
python3 scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --summary
```

输出：
```
============================================================
微信公众号文章获取工具
============================================================
🔍 正在获取文章内容...
   链接: https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA
✅ 获取成功: 2,941,216 字节

============================================================
📰 文章标题: AI 编码工具的底层架构：Cursor 是怎么给你补全代码的
============================================================

📋 文章摘要:
----------------------------------------
点击上方 前端Q，关注公众号 回复 加群，加入前端Q技术交流群

你每天在用的 AI 编码工具（Cursor、Copilot、Continue），它们的底层是怎么工作的？

你按下 Tab 键接受一行补全建议，背后经历了什么？Cursor 是怎么知道你要写什么代码的？为什么有时候补全精准到离谱，有时候又一坨废话？

答案藏在三个核心环节里：Context 收集、Prompt 组装、模型选择...
----------------------------------------
```

### 示例2：批量处理
```bash
#!/bin/bash
# batch_process.sh

ARTICLES=(
  "https://mp.weixin.qq.com/s/文章1"
  "https://mp.weixin.qq.com/s/文章2"
  "https://mp.weixin.qq.com/s/文章3"
)

for url in "${ARTICLES[@]}"; do
  filename=$(echo "$url" | md5sum | cut -d' ' -f1).txt
  python3 scripts/get_wechat_article.py "$url" --output "articles/$filename"
  echo "✅ 已处理: $url → articles/$filename"
done
```

## 🤝 贡献

欢迎贡献代码、报告问题或提出改进建议！

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- **姐夫大大**：提供了核心的技术思路和方法
- **微信公众号**：虽然反爬但数据可获取 😄
- **开源社区**：提供了丰富的技术参考

## 📞 联系

- GitHub: [@jeffchan813](https://github.com/jeffchan813)
- 项目地址: https://github.com/jeffchan813/wechat-article-reader

## 🚀 更新日志

### v1.0.0 (2026-03-26)
- 初始版本发布
- 基于 curl + 正则表达式的方法
- 已验证可获取《AI 编码工具的底层架构》文章
- 完整的脚本和文档

---

*最后更新: 2026年3月26日*
*创建者: 阿曼*
*技术提供: 姐夫大大*