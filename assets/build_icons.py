from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
root=Path(__file__).parent
icons={'grid':[[(3,3),(10,3),(10,10),(3,10)],[(14,3),(21,3),(21,10),(14,10)],[(3,14),(10,14),(10,21),(3,21)],[(14,14),(21,14),(21,21),(14,21)]],'check':[[(3,11),(6,8),(10,13),(19,4),(22,7),(10,19)]],'asset':[[(3,5),(21,5),(21,9),(3,9)],[(3,11),(21,11),(21,15),(3,15)],[(3,17),(21,17),(21,21),(3,21)]],'arrow':[[(3,10),(15,10),(11,6),(14,3),(23,12),(14,21),(11,18),(15,14),(3,14)]]}
symbols=[]; glyphs={'.notdef':TTGlyphPen(None).glyph()}
g=FontBuilder(1000,isTTF=True)
for k,polys in icons.items():
 q=TTGlyphPen(None);paths=[]
 for poly in polys:
  paths.append('M'+'L'.join(f'{x} {y}' for x,y in poly)+'Z')
  a=[(x*40,(24-y)*40) for x,y in poly];q.moveTo(a[0])
  for pt in a[1:]:q.lineTo(pt)
  q.closePath()
 symbols.append(f'<symbol id="{k}" viewBox="0 0 24 24"><path d="{"".join(paths)}"/></symbol>');glyphs[k]=q.glyph()
(root/'sprite.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg">'+''.join(symbols)+'</svg>')
order=list(glyphs);g.setupGlyphOrder(order);g.setupCharacterMap({0xE920+i:k for i,k in enumerate(icons)});g.setupGlyf(glyphs);g.setupHorizontalMetrics({k:(1000,0) for k in order});g.setupHorizontalHeader(ascent=1000,descent=0);g.setupNameTable({'familyName':'Kontur TO Icons','styleName':'Regular','uniqueFontIdentifier':'KonturTO-1','fullName':'Kontur TO Icons','psName':'KonturTO-Icons','version':'Version 1.0'});g.setupOS2(sTypoAscender=1000,sTypoDescender=0,usWinAscent=1000,usWinDescent=0);g.setupPost();g.setupMaxp();g.save(root/'KonturTO-Icons.ttf')
(root/'README.md').write_text('# Иконки Контур ТО\n\nОригинальный векторный набор: grid U+E920, check U+E921, asset U+E922, arrow U+E923. SVG-спрайт и TTF содержат одинаковые силуэты.\n',encoding='utf-8')
