#!/usr/bin/env python3
"""
WeChat Article Reader 技能测试脚本
验证技能是否正常工作
"""

import os
import sys
import subprocess

def test_basic_functionality():
    """测试基本功能"""
    print("🧪 测试 WeChat Article Reader 技能")
    print("=" * 60)
    
    # 测试文章链接（已验证可用的文章）
    test_url = "https://mp.weixin.qq.com/s/CV0O6D08AToSOJkFIz-ELA"
    
    print(f"测试文章: {test_url}")
    print(f"文章标题: AI 编码工具的底层架构：Cursor 是怎么给你补全代码的")
    print()
    
    # 测试1：获取摘要
    print("1. 测试获取摘要...")
    cmd = [sys.executable, "get_wechat_article.py", test_url, "--summary"]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(__file__))
    
    if result.returncode == 0:
        print("✅ 摘要获取测试通过")
        
        # 检查输出是否包含预期内容
        if "AI 编码工具" in result.stdout or "Cursor" in result.stdout:
            print("✅ 内容验证通过")
        else:
            print("⚠️  内容验证警告：可能未找到预期关键词")
    else:
        print(f"❌ 摘要获取测试失败: {result.stderr}")
        return False
    
    print()
    
    # 测试2：验证URL格式
    print("2. 测试URL验证...")
    cmd = [sys.executable, "get_wechat_article.py", "https://example.com/invalid"]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(__file__))
    
    if result.returncode != 0 and "无效的微信公众号文章链接" in result.stdout:
        print("✅ URL验证测试通过")
    else:
        print("❌ URL验证测试失败")
        return False
    
    print()
    
    # 测试3：测试帮助信息
    print("3. 测试帮助信息...")
    cmd = [sys.executable, "get_wechat_article.py", "--help"]
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(__file__))
    
    if result.returncode == 0 and "使用方法" in result.stdout:
        print("✅ 帮助信息测试通过")
    else:
        print("❌ 帮助信息测试失败")
        return False
    
    print()
    
    # 测试4：测试extract_content脚本
    print("4. 测试内容提取脚本...")
    
    # 先获取一个HTML文件用于测试
    test_html = "/tmp/test_wechat_article.html"
    if not os.path.exists(test_html):
        print("   需要先获取测试HTML文件...")
        cmd = [
            'curl', '-s', '-L',
            '-H', 'User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            '-H', 'Accept-Language: zh-CN,zh;q=0.9',
            '-H', 'Referer: https://mp.weixin.qq.com/',
            test_url,
            '-o', test_html
        ]
        subprocess.run(cmd, capture_output=True)
    
    if os.path.exists(test_html):
        cmd = [sys.executable, "extract_content.py", test_html]
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(__file__))
        
        if result.returncode == 0 and "文章标题" in result.stdout:
            print("✅ 内容提取测试通过")
        else:
            print("❌ 内容提取测试失败")
            return False
    else:
        print("⚠️  跳过内容提取测试（需要网络连接）")
    
    print()
    print("=" * 60)
    print("🎉 所有测试完成！")
    print()
    
    # 显示技能信息
    print("📋 技能信息:")
    print(f"   名称: wechat-article-reader")
    print(f"   版本: 1.0.0")
    print(f"   作者: 阿曼 (基于姐夫大大的方法)")
    print(f"   创建时间: 2026-03-26")
    print(f"   已验证文章: 《AI 编码工具的底层架构：Cursor 是怎么给你补全代码的》")
    print()
    
    print("🚀 技能已就绪，可以使用以下命令:")
    print(f"   python3 {os.path.join(os.path.dirname(__file__), 'get_wechat_article.py')} \"文章链接\"")
    print()
    
    return True

def check_dependencies():
    """检查依赖"""
    print("🔍 检查依赖...")
    
    # 使用兼容的 subprocess 调用
    import subprocess
    
    all_ok = True
    
    # 检查 curl
    try:
        result = subprocess.Popen(['curl', '--version'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = result.communicate()
        if result.returncode == 0:
            version = stdout.strip().split('\n')[0]
            print(f"✅ curl: {version}")
        else:
            print(f"❌ curl: 未安装")
            all_ok = False
    except Exception as e:
        print(f"❌ curl: 检查失败 - {e}")
        all_ok = False
    
    # 检查 python3
    try:
        result = subprocess.Popen(['python3', '--version'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = result.communicate()
        if result.returncode == 0:
            version = stdout.strip()
            print(f"✅ python3: {version}")
        else:
            print(f"❌ python3: 未安装")
            all_ok = False
    except Exception as e:
        print(f"❌ python3: 检查失败 - {e}")
        all_ok = False
    
    return all_ok

if __name__ == '__main__':
    print("WeChat Article Reader 技能测试")
    print("=" * 60)
    
    # 检查依赖
    if not check_dependencies():
        print("\n❌ 依赖检查失败，请安装缺失的依赖")
        sys.exit(1)
    
    print("\n" + "=" * 60)
    
    # 运行功能测试
    if test_basic_functionality():
        print("✅ 技能测试全部通过！")
        print("   现在可以正常使用 wechat-article-reader 技能了。")
        sys.exit(0)
    else:
        print("❌ 技能测试失败")
        print("   请检查错误信息并修复问题。")
        sys.exit(1)