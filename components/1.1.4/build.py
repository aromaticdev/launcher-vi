"""Run with Python 3 on Windows. Repackages the upstream release with Launcher VI's icon."""
import ctypes as c, hashlib, io, struct, tempfile, urllib.request, zipfile
from pathlib import Path
src = Path("vodka-continued-win64.zip").read_bytes() if Path("vodka-continued-win64.zip").exists() else urllib.request.urlopen("https://git.gtahub.st/ClemEsBot1/vodka-continued/releases/download/vodka-continued-1.1.4/vodka-continued-win64.zip", timeout=90).read()
if hashlib.sha256(src).hexdigest() != "53bab274f4f54d1a3e7fbef260e9fb7196be7a64b2b1ca7b32d7426ed1c6f892":
    raise ValueError("Unexpected upstream archive")
def branded(exe):
    ico = Path("icon.ico").read_bytes()
    k = c.WinDLL("kernel32", use_last_error=True)
    k.BeginUpdateResourceW.restype = c.c_void_p
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"gtavi.exe"
        path.write_bytes(exe)
        h = c.c_void_p(k.BeginUpdateResourceW(str(path), 0))
        if not h: raise c.WinError(c.get_last_error())
        def put(kind, ident, data):
            if not k.UpdateResourceW(h,c.c_void_p(kind),c.c_void_p(ident),0,data,len(data)):
                raise c.WinError(c.get_last_error())
        group = ico[:6]
        for i in range(struct.unpack_from("<H", ico, 4)[0]):
            entry = ico[6+16*i:22+16*i]
            size, start = struct.unpack_from("<II",entry,8)
            put(3,i+1,ico[start:start+size])
            group += entry[:12]+struct.pack("<H",i+1)
        put(14,1,group)
        if not k.EndUpdateResourceW(h,0): raise c.WinError(c.get_last_error())
        return path.read_bytes()
with zipfile.ZipFile(io.BytesIO(src)) as archive, zipfile.ZipFile("full-win64.zip","w") as out:
    for name in archive.namelist():
        if name.endswith("/") or name.startswith("linux/") or name=="vodka-continued-launcher.exe": continue
        data = archive.read(name)
        if name=="vodka-continued.exe":
            name,data="gtavi.exe",branded(data)
        out.writestr(zipfile.ZipInfo(name),data,zipfile.ZIP_DEFLATED)
    out.writestr(zipfile.ZipInfo("LauncherVI-NOTICE.txt"),Path("README.md").read_bytes())


