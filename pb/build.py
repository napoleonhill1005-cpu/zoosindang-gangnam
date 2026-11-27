"""pb/template.html + pb/data.json -> pb.html (저장소 루트)"""
import pathlib
root = pathlib.Path(__file__).resolve().parent
html = (root / 'template.html').read_text(encoding='utf-8')
data = (root / 'data.json').read_text(encoding='utf-8').replace('</', '<\\/')
(root.parent / 'pb.html').write_text(html.replace('__DATA__', data), encoding='utf-8')
print('pb.html built')
