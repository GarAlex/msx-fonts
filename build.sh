#!/bin/sh
# M80=/path/to/M80.COM ./build.sh : builds build/RUS.COM and build/RUS.BIN
cd "$(dirname "$0")" && mkdir -p build && T=$(mktemp -d) && sed 's/^BIN		EQU	0/BIN		EQU	1/' RUS.MAC > $T/B.MAC &&
python3 tools/build.py RUS.MAC $T/C && python3 tools/build.py $T/B.MAC $T/B && python3 - $T <<'EOF'
import sys
f=open('ALT.FNT','rb').read().ljust(2048,b'\0');out={}
for n,a in(('C',0x100),('B',0xA000)):
    b=open(sys.argv[1]+'/'+n,'rb').read();assert b[-256:-252]==b'RUS1' and len(f)==2048;out[n]=b[-256:];b+=f
    if n=='B':b=b'\xfe'+a.to_bytes(2,'little')+(a+len(b)-1).to_bytes(2,'little')+a.to_bytes(2,'little')+b
    name='build/RUS.'+{'C':'COM','B':'BIN'}[n];open(name,'wb').write(b);print(name,len(b),'bytes')
assert out['B']==out['C']
EOF
