#!/usr/bin/env python3
"""Build RUS.COM (Russian only), FONT.COM with all fonts, and a .BIN for BASIC for each font.
usage: M80=/path/to/M80.COM tools/build.py			all, into build/
       M80=/path/to/M80.COM tools/build.py MY.FNT MY.BIN [K]	your own font for BASIC. K: Russian keyboard,
								which a font with KOI-8 letters gets anyway
M80.COM is not included in this repository."""
import glob,os,re,shutil,subprocess,sys,tempfile
here=os.path.dirname(os.path.abspath(__file__));top=os.path.join(here,'..')
BLOCK=256;KBD=4 # the resident code ends each program; its keyboard flag is behind the mark
def assemble(src):
    m80=os.environ.get('M80') or sys.exit('Set M80=/path/to/M80.COM')
    with tempfile.TemporaryDirectory() as d:
        shutil.copyfile(m80,os.path.join(d,'M80.COM'))
        for f in glob.glob(os.path.join(top,'*.MAC')):
            b=open(f,encoding='ascii').read().replace('\n','\r\n').encode()+b'\x1a'
            open(os.path.join(d,os.path.basename(f)),'wb').write(b)
        n=src[:-4];p=subprocess.run([sys.executable,os.path.join(here,'cpm.py'),d,'M80.COM','%s,%s=%s'%(n,n,n)],stdin=subprocess.DEVNULL,capture_output=True,text=True)
        if p.returncode or 'No Fatal error' not in p.stdout:sys.exit('M80 failed on '+src+':\n'+p.stdout+p.stderr)
        subprocess.run([sys.executable,os.path.join(here,'rel.py'),os.path.join(d,n+'.REL'),os.path.join(d,'o')],check=True)
        b=open(os.path.join(d,'o'),'rb').read()
    if b[-BLOCK:-BLOCK+4]!=b'RUS3':sys.exit(src+': the resident code is not at the end')
    return b
def font(f):
    b=open(f,'rb').read()
    if len(b)==2055 and b[0]==0xFE:b=b[7:]
    if not 2040<=len(b)<=2048:sys.exit(f+': a font file has 2048 bytes')
    return b.ljust(2048,b'\0')
def russian(b): # as RUSFNT in CHOOSE.MAC
    g=lambda c:b[c*8:c*8+8]
    pairs=zip(b'\xe1\xe5\xeb\xed\xee\xef\xf2\xf3\xf4\xf7\xe8\xc1\xc5\xcf\xd2\xd3\xc8\xd5',b'AEKMHOPCTBXaeopcxy')
    return sum(g(a)==g(l) for a,l in pairs)>=3
def basic(code,fnt,keyboard):
    b=bytearray(code);b[-BLOCK+KBD]=keyboard;b+=fnt;w=lambda v:v.to_bytes(2,'little')
    return b'\xfe'+w(0xA000)+w(0xA000+len(b)-1)+w(0xA000)+bytes(b)
def write(out,b):
    os.makedirs(os.path.dirname(os.path.abspath(out)),exist_ok=True);open(out,'wb').write(b);print(os.path.relpath(out),len(b),'bytes')
if __name__=='__main__':
    code=assemble('BASIC.MAC')
    if len(sys.argv)>2:f=font(sys.argv[1]);write(sys.argv[2],basic(code,f,1 if sys.argv[3:]==['K'] or russian(f) else 0))
    else:
        rus=assemble('RUS.MAC');com=assemble('FONT.MAC')
        if not com[-BLOCK:]==rus[-BLOCK:]==code[-BLOCK:]:sys.exit('the resident code of the programs differs')
        if 0x100+len(com)+2048>0x4000:sys.exit('FONT.COM is too long, see BUFFER')
        names=[n.strip() for n in re.findall(r"^\tDB\t'(.{8})'$",open(os.path.join(top,'FONTS.MAC')).read(),re.M)]
        fonts={n:font(os.path.join(top,'fonts',n+'.FNT')) for n in names};print('fonts:',*names)
        write(os.path.join(top,'build','RUS.COM'),rus+fonts['RU'])
        write(os.path.join(top,'build','FONT.COM'),com+b''.join(fonts.values()))
        for n,f in fonts.items():write(os.path.join(top,'build',('RUS' if n=='RU' else n)+'.BIN'),basic(code,f,{'RU':1,'JP':2}.get(n,0)))
