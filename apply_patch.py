#!/usr/bin/env python3
"""Apply the English patch.  Usage: python3 apply_patch.py ORIGINAL.bin PATCH.ppf OUTPUT.bin
Never changes the original; also writes OUTPUT.cue.  Checks the original's SHA-1 first."""
import sys,os,struct,hashlib,shutil
SRC='e806b6c0ba8654e0367103031db8deeadceeca6a';DST='898ca6d9fc6976e869dc633bd09601f27c917119'
def sha(p):
    h=hashlib.sha1()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''):h.update(c)
    return h.hexdigest()
def main():
    if len(sys.argv)!=4:sys.exit(__doc__)
    a,p,o=sys.argv[1:]
    if os.path.exists(o):sys.exit('Output already exists: '+o)
    if sha(a)!=SRC:sys.exit('This is not the expected original image (SHA-1 differs). Nothing written.')
    d=open(p,'rb').read()
    if d[:6]!=b'PPF30\x02':sys.exit('Not a PPF 3.0 patch')
    shutil.copyfile(a,o);i=60
    with open(o,'r+b') as f:
        while i<len(d):
            off,n=struct.unpack_from('<QB',d,i);f.seek(off);f.write(d[i+9:i+9+n]);i+=9+n
    if sha(o)!=DST:sys.exit('Result is wrong (SHA-1 differs): do not use '+o)
    c=os.path.splitext(o)[0]+'.cue'
    if not os.path.exists(c):open(c,'w').write('FILE "%s" BINARY\n  TRACK 01 MODE2/2352\n    INDEX 01 00:00:00\n'%os.path.basename(o))
    print('Done, checked:',o)
main()
