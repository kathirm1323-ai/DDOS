import re

filepath = 'vulnerable_site.py'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update CSS Variables to Light Mode Amazon
new_css_vars = """:root{
  --bg:#EAEDED;--s:#FFFFFF;--b:#D5D9D9;
  --acc:#FFD814;--acc2:#F3A847;--g:#067D62;--r:#B12704;--y:#DE7921;
  --tx:#0F1111;--mt:#565959;
}"""
content = re.sub(r':root\{[^}]+\}', new_css_vars, content)

# 2. Fix the radial gradients on body (remove them)
content = content.replace('background:radial-gradient(circle,rgba(255,153,0,.08) 0%,transparent 70%);', 'display:none;')
content = content.replace('background:radial-gradient(circle,rgba(254,240,138,.05) 0%,transparent 70%);', 'display:none;')

# 3. Logo and Nav
old_logo = '''<div class="logo" style="display:flex;align-items:center;gap:0.2rem;cursor:pointer;" onclick="goto('home')">
    <span style="color:#fff;">Ama</span><span style="color:var(--acc);position:relative;">Zon<svg style="position:absolute;bottom:-8px;left:0;width:100%;height:10px;" viewBox="0 0 100 20" preserveAspectRatio="none"><path d="M0,5 Q50,20 100,5" stroke="#FF9900" stroke-width="3" fill="transparent"/></svg></span>
  </div>'''
new_logo = '''<div class="logo" style="display:flex;align-items:center;cursor:pointer;position:relative;padding-bottom:10px;margin-top:10px;" onclick="goto('home')">
    <span style="color:#fff; font-weight:700; font-size:1.8rem; letter-spacing:-1px; line-height:1;">amazon</span>
    <svg style="position:absolute; bottom:-2px; left:0; width:100%; height:16px;" viewBox="0 0 100 30" preserveAspectRatio="none">
      <path d="M5,15 Q50,35 90,10" stroke="#FF9900" stroke-width="4" fill="transparent" stroke-linecap="round"/>
      <path d="M85,6 L93,12 L82,16 Z" fill="#FF9900"/>
    </svg>
  </div>'''
content = content.replace(old_logo, new_logo)

# Update nav background to classic Amazon dark header
content = content.replace('background:rgba(19, 25, 33, 0.95);', 'background:#131921;')
content = content.replace('backdrop-filter:blur(20px);', '')

# 4. Product Card and General Backgrounds
content = content.replace('background:rgba(255,255,255,.03)', 'background:var(--s)')
content = content.replace('background:rgba(255,255,255,.04)', 'background:rgba(0,0,0,.04)')
content = content.replace('background:rgba(255,255,255,.07)', 'background:rgba(0,0,0,.07)')
content = content.replace('background:rgba(255,255,255,.08)', 'background:rgba(0,0,0,.08)')
content = content.replace('background:linear-gradient(135deg,#1c1917,#0a0a0a);', 'background:#F7F7F7; color:#565959;')
content = content.replace('background:linear-gradient(135deg,#1c1917,#0a0a0a)', 'background:#F7F7F7')

# 5. Buttons and Accents
content = content.replace('background:linear-gradient(135deg,var(--acc),#E38600);color:#000;', 'background:var(--acc);color:#0F1111; border:1px solid #FCD200;')
content = content.replace('background:linear-gradient(135deg,var(--acc),#b48c22);color:#000;', 'background:var(--acc);color:#0F1111; border:1px solid #FCD200;')
# Reset shadows
content = content.replace('box-shadow:0 4px 20px rgba(255,153,0,.3);', 'box-shadow:0 2px 5px rgba(213,217,217,.5);')
content = content.replace('box-shadow:0 6px 30px rgba(255,153,0,.45);', 'box-shadow:0 2px 5px rgba(213,217,217,.8);')
content = content.replace('box-shadow:0 4px 20px rgba(255,153,0,.2);', 'box-shadow:0 2px 5px rgba(213,217,217,.5);')
content = content.replace('box-shadow:0 4px 20px rgba(255,153,0,.25);', 'box-shadow:0 2px 5px rgba(213,217,217,.5);')
content = content.replace('box-shadow:0 6px 28px rgba(255,153,0,.4);', 'box-shadow:0 2px 5px rgba(213,217,217,.8);')

# 6. Hero section updates
content = content.replace('background:linear-gradient(to bottom, #131921, var(--bg));', 'background:var(--s);')
content = content.replace('background:linear-gradient(to right, #fff, #e2e8f0); -webkit-background-clip:text; color:transparent;', 'color:#0F1111;')
content = content.replace('color:#cbd5e1;', 'color:#565959;')
content = content.replace('background:rgba(255,255,255,0.02);', 'background:#F7F7F7;')
content = content.replace('box-shadow:0 20px 40px rgba(0,0,0,0.4);', 'box-shadow:0 4px 12px rgba(0,0,0,0.1);')
content = content.replace('color:#fff;font-weight:bold;">2 hrs 14 mins</span>', 'color:#B12704;font-weight:bold;">2 hrs 14 mins</span>')

# 7. Secondary button color in light mode
content = content.replace('border-color:rgba(255,255,255,.15);', 'border-color:rgba(0,0,0,.15);')

# 8. Price Color
content = content.replace('color:var(--acc2);', 'color:#B12704;')

# 9. Chart Grid
content = content.replace("grid:{color:'rgba(255,255,255,.05)'}", "grid:{color:'rgba(0,0,0,.05)'}")

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated to Amazon Authentic Light Theme")
