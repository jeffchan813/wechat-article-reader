# WeChat Article Reader 技能安装指南

## 技能概述

**wechat-article-reader** 是一个专门用于获取微信公众号文章内容的技能。它使用 curl 模拟浏览器请求 + 正则表达式提取的方法，绕过微信的反爬机制，快速获取文章完整内容。

## 技术特点

- ✅ **无需浏览器**：不依赖 Playwright 或 Chrome
- ✅ **快速高效**：整个过程不到 3 秒
- ✅ **轻量级**：只依赖 curl 和 Python 标准库
- ✅ **已验证有效**：已成功获取《AI 编码工具的底层架构》等文章
- ✅ **易于使用**：简单的命令行接口

## 安装步骤

### 1. 确认技能位置
技能已安装在：
```
/home/admin/.openclaw/skills/wechat-article-reader/
```

目录结构：
```
wechat-article-reader/
├── SKILL.md                    # 技能说明文档
├── scripts/                    # 脚本目录
│   ├── get_wechat_article.py   # 主脚本
│   ├── extract_content.py      # 辅助脚本
│   └── test_skill.py           # 测试脚本
└── references/                 # 参考文档
    ├── usage_examples.md       # 使用示例
    └── installation.md         # 本安装指南
```

### 2. 验证安装
运行测试脚本验证技能是否正常工作：

```bash
cd /home/admin/.openclaw/skills/wechat-article-reader/scripts
python3 test_skill.py
```

预期输出：
```
✅ 技能测试全部通过！
现在可以正常使用 wechat-article-reader 技能了。
```

### 3. 测试实际功能
使用已验证的文章进行测试：

```bash
python3 get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --summary
```

## 依赖要求

### 必需依赖
1. **curl**：命令行下载工具
   ```bash
   # 检查是否安装
   curl --version
   ```

2. **Python 3.6+**：脚本运行环境
   ```bash
   # 检查Python版本
   python3 --version
   ```

### Python 模块
所有需要的模块都是 Python 标准库的一部分：
- `re`：正则表达式
- `subprocess`：执行外部命令
- `argparse`：命令行参数解析
- `tempfile`：临时文件管理
- `urllib.parse`：URL 解析

无需额外安装任何 Python 包。

## 配置说明

### 请求头配置
技能使用以下请求头模拟浏览器：

```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Referer': 'https://mp.weixin.qq.com/',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1',
    'Cache-Control': 'max-age=0'
}
```

### 正则表达式模式
技能使用多个正则表达式模式提取内容，按优先级尝试：

1. `id="js_content"[^>]*>(.*?)</div>\s*<script`
2. `class="rich_media_content "[^>]*>(.*?)</div>`
3. `id="js_content"[^>]*>(.*?)</div>`
4. `class="rich_media_content"[^>]*>(.*?)</div>`

## 使用方法

### 基本命令
```bash
# 获取文章摘要
python3 get_wechat_article.py "文章链接"

# 保存到文件
python3 get_wechat_article.py "文章链接" --output article.txt

# 只显示摘要
python3 get_wechat_article.py "文章链接" --summary

# 显示完整内容
python3 get_wechat_article.py "文章链接" --full

# 提取图片链接
python3 get_wechat_article.py "文章链接" --images
```

### 在对话中使用
当用户分享微信公众号文章链接时，助手会自动使用此技能：

```
用户：https://mp.weixin.qq.com/s/文章ID 这个文章说什么

助手：正在获取文章内容...
[使用 wechat-article-reader 技能]
📰 文章标题: ...
📋 文章摘要: ...
```

## 故障排除

### 常见问题

#### 1. 获取失败
**症状**：curl 命令返回错误
**解决**：
- 检查网络连接
- 确认链接是否正确
- 尝试更换 User-Agent

#### 2. 内容提取失败
**症状**：找到 HTML 但无法提取内容
**解决**：
- 微信可能更新了页面结构
- 使用 `--html` 参数保存原始 HTML 用于调试
- 更新正则表达式模式

#### 3. 编码问题
**症状**：内容显示乱码
**解决**：
- 技能会自动尝试 UTF-8 和 GBK 编码
- 可以手动指定编码

### 调试模式
```bash
# 保存原始HTML并显示详细日志
python3 get_wechat_article.py "文章链接" --verbose --html debug.html
```

## 性能优化

### 缓存策略
对于频繁访问的文章，可以考虑实现缓存：

```bash
# 示例缓存脚本
CACHE_DIR="$HOME/.cache/wechat_articles"
mkdir -p "$CACHE_DIR"

# 检查缓存
cache_key=$(echo "文章链接" | md5sum | cut -d' ' -f1)
cache_file="$CACHE_DIR/$cache_key"

if [ -f "$cache_file" ]; then
    echo "使用缓存内容"
    cat "$cache_file"
else
    echo "获取新内容"
    python3 get_wechat_article.py "文章链接" --output "$cache_file"
    cat "$cache_file"
fi
```

### 并发限制
避免过于频繁地请求微信服务器，建议：
- 单次请求间隔至少 1 秒
- 批量处理时添加延迟
- 监控响应状态码

## 更新维护

### 定期检查
建议每月检查一次技能是否仍然有效：

```bash
# 使用测试文章验证
python3 get_wechat_article.py "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA" --summary
```

### 更新正则表达式
如果技能失效，可能需要更新正则表达式：

1. 获取最新的 HTML 结构
   ```bash
   curl -s "文章链接" -o latest.html
   ```

2. 分析新的 HTML 结构
3. 更新 scripts/get_wechat_article.py 中的正则表达式

## 安全注意事项

1. **遵守 robots.txt**：尊重网站的爬虫政策
2. **频率限制**：不要过于频繁地请求
3. **内容使用**：仅用于个人学习和研究
4. **版权尊重**：尊重原作者版权

## 技能集成

### 集成到 OpenClaw
技能已正确安装在 OpenClaw 技能目录，助手会自动识别和使用。

### 集成到其他系统
可以将技能脚本复制到其他系统使用：

```bash
# 复制技能
cp -r /home/admin/.openclaw/skills/wechat-article-reader ~/my-tools/

# 在其他系统使用
cd ~/my-tools/wechat-article-reader/scripts
python3 get_wechat_article.py "文章链接"
```

## 支持与反馈

如果遇到问题：
1. 查看 `references/` 目录中的文档
2. 运行测试脚本诊断问题
3. 保存调试信息用于分析

## 版本历史

### v1.0.0 (2026-03-26)
- 初始版本发布
- 基于 curl + 正则表达式的方法
- 已验证可获取《AI 编码工具的底层架构》文章
- 完整的技能框架和文档

---
*安装完成时间: 2026年3月26日 00:13*
*技能创建者: 阿曼*
*技术提供: 姐夫大大*