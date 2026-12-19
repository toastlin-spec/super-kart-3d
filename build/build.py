"""把 build/game.src.html 組成可離線遊玩的單檔 index.html（內嵌 Tailwind CSS 與 three.js r128）。"""
import pathlib, subprocess

root = pathlib.Path(__file__).resolve().parent.parent
build = root / 'build'
subprocess.run(['npx', 'tailwindcss', '-c', 'build/tailwind.config.js', '-i', 'build/tailwind.in.css',
                '-o', 'build/tailwind.out.css', '--minify'], cwd=root, check=True)

s = (build / 'game.src.html').read_text(encoding='utf-8')
css = (build / 'tailwind.out.css').read_text(encoding='utf-8')
three = (root / 'node_modules/three/build/three.min.js').read_text(encoding='utf-8')
s = s.replace('<!--BUILD:TAILWIND-->', '<style id="tailwind-compiled">' + css + '</style>')
s = s.replace('<!--BUILD:THREE-->', '<script id="threejs-r128">' + three + '</script>')
s = s.replace("a.download = '超能卡丁車3D_多關卡離線版.html';", "a.download = '超能卡丁車3D_獨立版.html';")
(root / 'index.html').write_text(s, encoding='utf-8')
print('已輸出 index.html')
