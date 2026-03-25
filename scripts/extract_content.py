#!/usr/bin/env python3
"""
从 HTML 文件提取微信公众号文章内容
用于调试和批量处理
"""

import re
import sys
import os

def extract_from_file(html_file):
    """从 HTML 文件提取内容"""
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html = f.read()
    except UnicodeDecodeError:
        try:
            with open(html_file, 'r', encoding='gbk') as f:
                html = f.read()
        except:
            print(f"❌ 无法读取文件编码: {html_file}")
            return None
    
    print(f"📄 读取文件: {html_file} ({len(html):,} 字符)")
    
    # 提取内容
    patterns = [
        r'id="js_content"[^>]*>(.*?)</div>\s*<script',
        r'class="rich_media_content "[^>]*>(.*?)</div>',
        r'id="js_content"[^>]*>(.*?)</div>',
        r'class="rich_media_content"[^>]*>(.*?)</div>',
    ]
    
    for i, pattern in enumerate(patterns):
        match = re.search(pattern, html, re.DOTALL)
        if match:
            print(f"✅ 使用模式 {i+1} 找到内容")
            content = match.group(1)
            
            # 清理 HTML 标签
            text = re.sub(r'<[^>]+>', '\n', content)
            text = re.sub(r'\n{3,}', '\n\n', text).strip()
            text = re.sub(r'[ \t]+', ' ', text)
            
            # 提取标题
            title_match = re.search(r'<title>(.*?)</title>', html)
            title = title_match.group(1).strip() if title_match else "未知标题"
            
            # 提取图片
            img_pattern = r'<img[^>]*src="([^"]+)"[^>]*>'
            images = re.findall(img_pattern, content)
            images = [img for img in images if img and not img.startswith('data:')]
            
            return {
                'title': title,
                'content': text,
                'images': images,
                'length': len(text)
            }
    
    print("❌ 未找到文章内容")
    return None

def main():
    if len(sys.argv) < 2:
        print("使用方法: python3 extract_content.py <html文件> [输出文件]")
        print("示例: python3 extract_content.py article.html output.txt")
        return 1
    
    html_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    if not os.path.exists(html_file):
        print(f"❌ 文件不存在: {html_file}")
        return 1
    
    result = extract_from_file(html_file)
    if result is None:
        return 1
    
    print("\n" + "=" * 60)
    print(f"📰 文章标题: {result['title']}")
    print("=" * 60)
    print(f"\n📝 内容长度: {result['length']:,} 字符")
    print(f"🖼️  图片数量: {len(result['images'])}")
    
    # 显示前500字符
    preview = result['content'][:500]
    if len(result['content']) > 500:
        preview += "..."
    
    print("\n📋 内容预览:")
    print("-" * 40)
    print(preview)
    print("-" * 40)
    
    # 保存到文件
    if output_file:
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(result['content'])
            print(f"\n💾 已保存到: {output_file}")
        except Exception as e:
            print(f"❌ 保存失败: {e}")
    
    # 显示图片链接
    if result['images']:
        print(f"\n🖼️  图片链接:")
        for i, img in enumerate(result['images'][:3], 1):  # 只显示前3张
            print(f"  {i}. {img}")
        if len(result['images']) > 3:
            print(f"  ... 还有 {len(result['images']) - 3} 张图片")
    
    return 0

if __name__ == '__main__':
    sys.exit(main())