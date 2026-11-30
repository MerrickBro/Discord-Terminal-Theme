import re, sys, argparse

# --== VARIABLES ==--
tokenPattern = re.compile(r'[a-zA-Z][\w-]*_[\w-]{5,6}')
profileClasses = ':is(.user-profile-popout, .user-profile-modal, .user-profile-modal-v2, .user-profile-sidebar)'


# -= readTokens =-
def readTokens(path):
    text = open(path, encoding='utf-8', errors='ignore').read()
    return {t for t in re.findall(r'[a-zA-Z][\w-]*_[\w-]{5,6}', text) if tokenPattern.fullmatch(t)}


# -= readDomTokens =-
def readDomTokens(paths):
    found = set()
    for path in paths:
        text = open(path, encoding='utf-8', errors='ignore').read()
        for attr in re.findall(r'class="([^"]*)"', text):
            found.update(t for t in attr.split() if tokenPattern.fullmatch(t))
    return found


# -= hashOf =-
def hashOf(token):
    return token.rsplit('_', 1)[1] if '_' in token else ''


# -= convertSelector =-
def convertSelector(sel, tok, dom, stats):
    fuzzy = re.findall(r'\[class\*="([^"]+)"\]', sel)
    exactHashes = {hashOf(y.strip()) for y in fuzzy if y.strip() in tok}
    exactHashes |= {hashOf(y) for y in re.findall(r'\.([a-zA-Z][\w-]*_[\w-]{6})', sel)}
    owners = {}
    for y in {y.strip() for y in fuzzy if y.strip() not in tok and '_' in y}:
        for t in tok:
            if t.startswith(y):
                owners.setdefault(hashOf(t), set()).add(y)
    shared = {h for h, v in owners.items() if len(v) >= 2}

    def replace(m):
        y = m.group(1).strip()
        if y in tok:
            stats['exact'] += 1
            return '.' + y
        if y.startswith('user-profile') or y == 'userProfile':
            stats['exact'] += 1
            return profileClasses
        cands = [t for t in tok if (t.startswith(y) if '_' in y else y in t)]
        picked = {t for t in cands if t in dom or hashOf(t) in exactHashes or hashOf(t) in shared}
        if 0 < len(cands) <= 12:
            picked = set(cands)
        if not picked:
            stats['kept'] += 1
            stats['keptNames'][y] = stats['keptNames'].get(y, 0) + 1
            return m.group(0)
        stats['converted'] += 1
        picked = sorted(p for p in picked if re.fullmatch(r'[a-zA-Z][\w-]*', p))
        return '.' + picked[0] if len(picked) == 1 else ':is(' + ', '.join('.' + p for p in picked) + ')'

    return re.sub(r'\[class\*="([^"]+)"\]', replace, sel)


# -= main =-
def main():
    ap = argparse.ArgumentParser(description='Rewrite [class*="x_"] selectors as exact Discord classes.')
    ap.add_argument('source')
    ap.add_argument('output')
    ap.add_argument('--classes', required=True, help='classes.txt from the DevTools dump')
    ap.add_argument('--dom', nargs='*', default=[], help='saved page.html or DOM snippets')
    a = ap.parse_args()
    dom = readDomTokens(a.dom)
    tok = readTokens(a.classes) | dom
    stats = {'exact': 0, 'converted': 0, 'kept': 0, 'keptNames': {}}
    src = open(a.source, encoding='utf-8').read()
    out = re.sub(r'(?<=[{};])([^{}]+?)(?=\{)', lambda m: m.group(1) if '@' in m.group(1).split('*/')[-1][:3] else convertSelector(m.group(1), tok, dom, stats), src)
    open(a.output, 'w', encoding='utf-8').write(out)
    print(f"exact {stats['exact']}, converted {stats['converted']}, kept {stats['kept']}")
    for name, n in sorted(stats['keptNames'].items(), key=lambda kv: -kv[1]):
        print(f'  kept {n}x [class*="{name}"]')


if __name__ == '__main__':
    main()
