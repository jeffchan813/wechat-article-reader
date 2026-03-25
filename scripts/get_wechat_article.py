#!/usr/bin/env python3
"""
微信公众号文章获取工具
基于 curl + 正则表达式的方法，绕过微信反爬机制
"""

import os
import sys
import re
import argparse
import subprocess
import tempfile
from datetime import datetime
from urllib.parse import urlparse

def validate_wechat_url(url):
    """验证是否为微信公众号文章链接"""
    parsed = urlparse(url)
    
    # 检查域名
    if parsed.netloc not in ['mp.weixin.qq.com', 'weixin.qq.com']:
        return False
    
    # 检查路径格式
    if not parsed.path.startswith('/s/'):
        return False
    
    return True

def fetch_html(url, user_agent=None):
    """使用 curl 获取 HTML 内容"""
    if user_agent is None:
        user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    
    # 创建临时文件
    with tempfile.NamedTemporaryFile(mode='w+', suffix='.html', delete=False) as tmp:
        html_file = tmp.name
    
    try:
        # 构建 curl 命令
        cmd = [
            'curl', '-s', '-L',
            '-H', f'User-Agent: {user_agent}',
            '-H', 'Accept-Language: zh-CN,zh;q=0.9',
            '-H', 'Referer: https://mp.weixin.qq.com/',
            '-H', 'Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            '-H', 'Accept-Encoding: gzip, deflate, br',
            '-H', 'Connection: keep-alive',
            '-H', 'Upgrade-Insecure-Requests: 1',
            '-H', 'Cache-Control: max-age=0',
            url,
            '-o', html_file
        ]
        
        print(f"🔍 正在获取文章内容...")
        print(f"   链接: {url}")
        
        # 执行 curl 命令（兼容旧版本 Python）
        import subprocess
        process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = process.communicate()
        
        if process.returncode != 0:
            print(f"❌ 获取失败: {stderr}")
            os.unlink(html_file)
            return None
        
        # 读取 HTML 内容
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        file_size = os.path.getsize(html_file)
        print(f"✅ 获取成功: {file_size:,} 字节")
        
        return html_file, html_content
        
    except Exception as e:
        print(f"❌ 获取过程中出错: {e}")
        if os.path.exists(html_file):
            os.unlink(html_file)
        return None

def extract_content(html_content, verbose=False):
    """从 HTML 中提取文章内容"""
    
    if verbose:
        print("🔍 正在提取文章内容...")
    
    # 尝试多种匹配模式
    patterns = [
        # 主模式：js_content 标签
        r'id="js_content"[^>]*>(.*?)</div>\s*<script',
        # 备选模式1：rich_media_content 类
        r'class="rich_media_content "[^>]*>(.*?)</div>',
        # 备选模式2：简单的 js_content
        r'id="js_content"[^>]*>(.*?)</div>',
        # 备选模式3：rich_media_content
        r'class="rich_media_content"[^>]*>(.*?)</div>',
    ]
    
    content = None
    used_pattern = None
    
    for i, pattern in enumerate(patterns):
        match = re.search(pattern, html_content, re.DOTALL)
        if match:
            content = match.group(1)
            used_pattern = i
            if verbose:
                pattern_names = ['js_content 标签', 'rich_media_content 类', '简单 js_content', 'rich_media_content']
                print(f"✅ 使用模式 {i+1}: {pattern_names[i]}")
            break
    
    if content is None:
        if verbose:
            print("❌ 未找到文章内容")
        return None
    
    # 提取标题
    title_match = re.search(r'<title>(.*?)</title>', html_content)
    title = title_match.group(1).strip() if title_match else "未知标题"
    
    # 清理 HTML 标签
    text = re.sub(r'<[^>]+>', '\n', content)
    
    # 清理空白字符
    text = re.sub(r'[ \t]+', ' ', text)  # 多个空格合并为一个
    text = re.sub(r'\n{3,}', '\n\n', text)  # 多个空行合并为两个
    text = text.strip()
    
    # 提取图片链接
    img_pattern = r'<img[^>]*src="([^"]+)"[^>]*>'
    images = re.findall(img_pattern, content)
    
    # 过滤无效图片链接
    images = [img for img in images if img and not img.startswith('data:')]
    
    if verbose:
        print(f"📄 标题: {title}")
        print(f"📝 正文长度: {len(text):,} 字符")
        print(f"🖼️  图片数量: {len(images)}")
    
    return {
        'title': title,
        'content': text,
        'images': images,
        'raw_html': html_content,
        'pattern_used': used_pattern
    }

def generate_summary(text, max_length=500):
    """生成文章摘要"""
    if len(text) <= max_length:
        return text
    
    # 尝试找到合适的截断点（段落结束）
    truncated = text[:max_length]
    
    # 查找最后一个句号或段落结束
    last_period = truncated.rfind('。')
    last_newline = truncated.rfind('\n\n')
    
    if last_period > max_length * 0.7:  # 如果句号在70%位置之后
        return text[:last_period + 1] + '...'
    elif last_newline > max_length * 0.7:
        return text[:last_newline] + '...'
    else:
        return truncated + '...'

def save_to_file(content, filename, output_format='text'):
    """保存内容到文件"""
    try:
        if output_format == 'text':
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
        elif output_format == 'html':
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
        
        file_size = os.path.getsize(filename)
        print(f"💾 已保存到: {filename} ({file_size:,} 字节)")
        return True
        
    except Exception as e:
        print(f"❌ 保存文件失败: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description='获取微信公众号文章内容')
    parser.add_argument('url', help='微信公众号文章链接')
    parser.add_argument('--output', '-o', help='保存到文件')
    parser.add_argument('--summary', '-s', action='store_true', help='只显示摘要')
    parser.add_argument('--full', '-f', action='store_true', help='显示完整内容')
    parser.add_argument('--images', '-i', action='store_true', help='提取图片链接')
    parser.add_argument('--html', action='store_true', help='保存原始HTML')
    parser.add_argument('--verbose', '-v', action='store_true', help='详细输出')
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("微信公众号文章获取工具")
    print("=" * 60)
    
    # 验证 URL
    if not validate_wechat_url(args.url):
        print(f"❌ 无效的微信公众号文章链接: {args.url}")
        print("   正确的格式: https://mp.weixin.qq.com/s/文章ID")
        return 1
    
    # 获取 HTML
    result = fetch_html(args.url)
    if result is None:
        return 1
    
    html_file, html_content = result
    
    # 保存原始 HTML（如果需要）
    if args.html:
        html_output = args.output if args.output else 'wechat_article.html'
        if save_to_file(html_content, html_output, 'html'):
            print(f"📄 原始HTML已保存: {html_output}")
    
    # 提取内容
    article = extract_content(html_content, args.verbose)
    if article is None:
        print("❌ 无法提取文章内容")
        os.unlink(html_file)
        return 1
    
    # 清理临时文件
    os.unlink(html_file)
    
    # 输出结果
    print("\n" + "=" * 60)
    print(f"📰 文章标题: {article['title']}")
    print("=" * 60)
    
    if args.summary:
        summary = generate_summary(article['content'], 500)
        print("\n📋 文章摘要:")
        print("-" * 40)
        print(summary)
        print("-" * 40)
    elif args.full:
        print("\n📄 完整内容:")
        print("-" * 40)
        print(article['content'])
        print("-" * 40)
    else:
        # 默认显示摘要
        summary = generate_summary(article['content'], 1000)
        print("\n📋 文章摘要:")
        print("-" * 40)
        print(summary)
        print("-" * 40)
        print(f"\n📝 完整内容长度: {len(article['content']):,} 字符")
    
    # 显示图片信息
    if args.images and article['images']:
        print(f"\n🖼️  发现 {len(article['images'])} 张图片:")
        for i, img_url in enumerate(article['images'][:5], 1):  # 只显示前5张
            print(f"  {i}. {img_url}")
        if len(article['images']) > 5:
            print(f"  ... 还有 {len(article['images']) - 5} 张图片")
    
    # 保存到文件
    if args.output and not args.html:
        if save_to_file(article['content'], args.output):
            print(f"\n✅ 文章内容已保存到: {args.output}")
    
    print(f"\n🎉 获取完成!")
    print(f"   时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   标题: {article['title']}")
    print(f"   长度: {len(article['content']):,} 字符")
    print(f"   图片: {len(article['images'])} 张")
    
    return 0

if __name__ == '__main__':
    sys.exit(main())