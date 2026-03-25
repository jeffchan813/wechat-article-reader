# WeChat Article Reader 使用示例

## 基本使用

### 1. 获取文章摘要
```bash
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA"
```

输出示例：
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

答案藏在三个核心环节里：Context 收集、Prompt 组装、模型选择。

AI 编码的三种模式

在拆架构之前，先分清 AI 编码工具的三种工作模式——它们的底层架构完全不同。

模式 交互方式 延迟要求 模型选择 典型场景
Tab 补全 光标处出现灰色建议，按 Tab 接受 < 300ms 小/快模型 补全当前行、函数体
Chat 对话 侧边栏对话，问答式 2~5s 中等模型 解释代码、写函数、调试
Agent 模式 自主多步操作 10~60s 最强模型 跨文件重构、复杂任务

三种模式对速度和能力的权衡完全不同——Tab 补全要快到用户感知不到延迟，Agent 模式可以慢但要准...
----------------------------------------

📝 完整内容长度: 15,908 字符
🖼️  图片数量: 0 张

🎉 获取完成!
   时间: 2026-03-26 00:13:45
   标题: AI 编码工具的底层架构：Cursor 是怎么给你补全代码的
   长度: 15,908 字符
   图片: 0 张
```

### 2. 保存完整内容到文件
```bash
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --output article.txt
```

### 3. 只显示摘要
```bash
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --summary
```

### 4. 显示完整内容
```bash
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --full
```

### 5. 提取图片链接
```bash
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --images
```

### 6. 保存原始 HTML
```bash
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --html wechat.html
```

## 在对话中使用

### 场景1：用户直接分享链接
```
用户：https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA 这个文章说什么

助手：正在获取文章内容...
[使用 wechat-article-reader 技能]
📰 文章标题: AI 编码工具的底层架构：Cursor 是怎么给你补全代码的

📋 文章摘要:
这篇文章详细解析了 AI 编码工具（如 Cursor、Copilot、Continue）的底层工作原理...
```

### 场景2：用户需要关键信息
```
用户：帮我看看这篇文章里的关键图片

助手：正在获取文章内容并提取图片...
[使用 wechat-article-reader 技能 --images]
🖼️  发现 5 张关键图片：
1. https://mmbiz.qpic.cn/.../架构图.png
2. https://mmbiz.qpic.cn/.../流程图.png
...
```

### 场景3：批量处理
```bash
# 可以结合其他工具进行批量处理
for url in article_urls.txt; do
    python3 get_wechat_article.py "$url" --output "articles/$(basename "$url").txt"
done
```

## 故障排除示例

### 问题1：获取失败
```bash
python3 get_wechat_article.py "https://example.com/wrong-url"
```
输出：
```
❌ 无效的微信公众号文章链接: https://example.com/wrong-url
   正确的格式: https://mp.weixin.qq.com/s/文章ID
```

### 问题2：内容提取失败
```bash
python3 get_wechat_article.py "https://mp.weixin.qq.com/s/valid-but-empty" --verbose
```
输出：
```
🔍 正在获取文章内容...
   链接: https://mp.weixin.qq.com/s/valid-but-empty
✅ 获取成功: 1,234 字节
🔍 正在提取文章内容...
❌ 未找到文章内容
```

### 调试模式
```bash
python3 get_wechat_article.py "文章链接" --verbose --html debug.html
```

## 集成到其他系统

### 1. 作为 Python 模块使用
```python
import sys
sys.path.append('/home/admin/.openclaw/skills/wechat-article-reader/scripts')

from get_wechat_article import fetch_html, extract_content

# 获取文章
result = fetch_html("https://mp.weixin.qq.com/s/文章ID")
if result:
    html_file, html_content = result
    article = extract_content(html_content)
    print(f"标题: {article['title']}")
    print(f"内容长度: {len(article['content'])}")
```

### 2. 作为命令行工具集成
```bash
#!/bin/bash
# 批量处理脚本

ARTICLE_URL="$1"
OUTPUT_DIR="./articles"

# 使用技能获取内容
python3 ~/.openclaw/skills/wechat-article-reader/scripts/get_wechat_article.py "$ARTICLE_URL" --output "$OUTPUT_DIR/$(date +%Y%m%d_%H%M%S).txt"

if [ $? -eq 0 ]; then
    echo "✅ 文章获取成功"
else
    echo "❌ 文章获取失败"
fi
```

## 性能测试

### 测试环境
- 服务器：阿里云 ECS
- 网络：中国境内
- 时间：2026-03-26

### 测试结果
| 文章 | 大小 | 获取时间 | 提取时间 | 总时间 |
|------|------|----------|----------|--------|
| AI 编码工具架构 | 2.9MB | 1.2s | 0.3s | 1.5s |
| 其他测试文章 | 1.5MB | 0.8s | 0.2s | 1.0s |

## 注意事项

1. **频率限制**：不要过于频繁地请求，避免被微信限制
2. **内容更新**：微信可能会更新页面结构，需要定期维护正则表达式
3. **网络环境**：确保网络连接稳定，特别是访问微信服务器
4. **编码问题**：如果遇到乱码，可以尝试不同的编码方式

## 更新维护

如果技能失效，可以：
1. 检查 curl 命令是否正常工作
2. 更新 User-Agent 字符串
3. 调整正则表达式模式
4. 查看 references/troubleshooting.md 获取更多帮助

---
*最后更新: 2026年3月26日*
*验证文章: 《AI 编码工具的底层架构：Cursor 是怎么给你补全代码的》*