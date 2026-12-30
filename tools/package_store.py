import os,zipfile
F=["index.html","data.js"]+["img/"+f for f in sorted(os.listdir("img")) if f!="ogp.jpg"]+["snd/"+f for f in sorted(os.listdir("snd")) if f.endswith(".mp3")]
with zipfile.ZipFile("build/kuma-sagashi-web.zip","w",zipfile.ZIP_DEFLATED) as z:
    for f in F: z.write(f,f)
print(len(F),round(os.path.getsize("build/kuma-sagashi-web.zip")/1e6,1),"MB")
