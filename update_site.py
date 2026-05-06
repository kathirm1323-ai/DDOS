import re
import os

filepath = 'vulnerable_site.py'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update CSS Variables
new_css_vars = """:root{
  --bg:#0A0D14;--s:rgba(255,255,255,.03);--b:rgba(255,255,255,.08);
  --acc:#FF9900;--acc2:#FFB84D;--g:#10b981;--r:#ef4444;--y:#FF9900;
  --tx:#f1f5f9;--mt:#94a3b8;
}"""
content = re.sub(r':root\{[^}]+\}', new_css_vars, content)

# 2. Update gradients and shadows related to the old gold color (#d4af37, #b48c22, rgba(212,175,55))
content = content.replace('#b48c22', '#E38600')
content = content.replace('rgba(212,175,55,', 'rgba(255,153,0,')
content = content.replace('#d4af37', '#FF9900')
content = content.replace('#fef08a', '#FFB84D')

# 3. Update Nav Bar & Logo
old_nav = '''<nav>
  <div class="logo">LuxeMart.</div>
  <div class="nav-center">
    <a onclick="goto('home')" id="nh" class="active">Home</a>
    <a onclick="goto('shop')" id="ns">Shop</a>
    <a onclick="goto('cart')" id="nc">Cart</a>
    <a onclick="goto('monitor')" id="nm">🛡 Security Monitor</a>
  </div>'''

new_nav = '''<nav style="background:rgba(19, 25, 33, 0.95); border-bottom:1px solid #232f3e;">
  <div class="logo" style="display:flex;align-items:center;gap:0.2rem;cursor:pointer;" onclick="goto('home')">
    <span style="color:#fff;">Ama</span><span style="color:var(--acc);position:relative;">Zon<svg style="position:absolute;bottom:-8px;left:0;width:100%;height:10px;" viewBox="0 0 100 20" preserveAspectRatio="none"><path d="M0,5 Q50,20 100,5" stroke="#FF9900" stroke-width="3" fill="transparent"/></svg></span>
  </div>
  <div class="nav-center" style="flex:1; max-width:600px; margin:0 2rem; display:flex; align-items:center;">
    <div style="display:flex; width:100%; background:#fff; border-radius:6px; overflow:hidden; height:38px;">
      <select style="background:#f3f3f3; border:none; border-right:1px solid #ddd; padding:0 10px; color:#333; outline:none; cursor:pointer; font-size:0.8rem;"><option>All</option></select>
      <input type="text" placeholder="Search AmaZon..." style="flex:1; background:transparent; border:none; color:#0f1111; padding:0 1rem; outline:none; font-family:inherit; font-size:0.95rem;">
      <button style="background:#FFB84D; border:none; padding:0 1.2rem; cursor:pointer; font-weight:bold; color:#000; font-size:1rem;">🔍</button>
    </div>
  </div>
  <div class="nav-links" style="display:flex; gap:1.2rem; margin-right:1.5rem;">
    <a onclick="goto('home')" id="nh" class="active" style="cursor:pointer; color:#fff; transition:0.2s;">Home</a>
    <a onclick="goto('shop')" id="ns" style="cursor:pointer; color:#fff; transition:0.2s;">Shop</a>
    <a onclick="goto('monitor')" id="nm" style="cursor:pointer; color:var(--acc); font-weight:600;">🛡 Monitor</a>
  </div>'''

content = content.replace(old_nav, new_nav)

# Update CSS for nav-links (since we replaced nav-center)
content = content.replace('.nav-center a', '.nav-links a')

# 4. Update Hero Section
old_hero = '''<div class="hero">
    <h1>Next-Gen Tech,<br>Delivered Fast.</h1>
    <p>Premium gadgets for the modern professional. Free shipping on orders over $50.</p>
    <div class="hero-cta">
      <button class="btn-pri" onclick="goto('shop')">Browse Collection →</button>
      <button class="btn-sec" onclick="goto('monitor')">🛡 View Security Monitor</button>
    </div>
  </div>'''

new_hero = '''<div class="hero" style="padding:5rem 3%; background:linear-gradient(to bottom, #131921, var(--bg)); border-bottom:1px solid var(--b); text-align:left; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:2rem;">
    <div style="max-width:650px;">
      <h1 style="font-size:clamp(2.5rem,5vw,4.2rem); margin-bottom:1.2rem; background:linear-gradient(to right, #fff, #e2e8f0); -webkit-background-clip:text; color:transparent; line-height:1.1;">Everything you need,<br>delivered <span style="color:var(--acc);">fast</span>.</h1>
      <p style="font-size:1.15rem; margin-bottom:2.5rem; color:#cbd5e1; max-width:550px;">Shop millions of products with fast, free delivery. Protected in real-time by our Enterprise-Grade ML Firewall.</p>
      <div class="hero-cta" style="justify-content:flex-start;">
        <button class="btn-pri" style="background:var(--acc); color:#0f1111; padding:1rem 2.5rem; font-size:1rem; box-shadow:0 4px 20px rgba(255,153,0,0.2);" onclick="goto('shop')">Shop Prime Deals →</button>
        <button class="btn-sec" style="padding:1rem 2.5rem; font-size:1rem;" onclick="goto('monitor')">🛡 View ML Monitor</button>
      </div>
    </div>
    <div style="flex:1; min-width:300px; display:flex; justify-content:center;">
       <div style="width:100%; max-width:420px; background:rgba(255,255,255,0.02); border:1px solid var(--b); border-radius:24px; backdrop-filter:blur(16px); padding:2rem; box-shadow:0 20px 40px rgba(0,0,0,0.4); position:relative; overflow:hidden;">
          <div style="position:absolute; top:0; left:0; right:0; height:4px; background:linear-gradient(90deg, transparent, var(--acc), transparent);"></div>
          <div style="font-size:3.5rem; margin-bottom:1rem;">📦</div>
          <div style="font-size:1.4rem; font-weight:800; color:var(--acc); margin-bottom:0.5rem;">Prime Delivery</div>
          <div style="color:var(--mt); font-size:0.95rem; line-height:1.5;">Order within <span style="color:#fff;font-weight:bold;">2 hrs 14 mins</span> for same-day delivery. Protected checkout guaranteed.</div>
       </div>
    </div>
  </div>'''
content = content.replace(old_hero, new_hero)

# 5. Fix Title & print statement
content = content.replace('<title>LuxeMart', '<title>AmaZon Clone')
content = content.replace('LuxeMart E-Commerce', 'AmaZon Clone E-Commerce')

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Replacements complete.")
