#!/usr/bin/env python3
"""Monta um video vertical 1080x1920 a partir de uma gravacao do Studio.
Uso: montar.py roteiro.json
roteiro.json = {"fonte":"x.mp4","saida":"y.mp4","titulo":"NOOB vs 999.999X MINER",
  "linhas":[{"en":"narration in english","pt":"legenda em portugues"}, ...]}
Narracao: filtro flite do ffmpeg (voz slt). Musica: musica.wav (neste diretorio)."""
import json, subprocess, sys, os, tempfile
import numpy as np, scipy.io.wavfile as w
R = json.load(open(sys.argv[1])); AQUI = os.path.dirname(os.path.abspath(__file__))
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SR = 44100; tmp = tempfile.mkdtemp()
dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",R["fonte"]]))
T = min(dur, 59.0)
# narracao: cada linha logo depois da anterior
vozes = []; t = 0.2
for i, l in enumerate(R["linhas"]):
    f = f"{tmp}/n{i}.wav"
    subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-f","lavfi","-i",f"flite=text='{l['en']}':voice=slt","-ar",str(SR),f],check=True)
    r, x = w.read(f); x = x.astype(float)/32768; x = x.mean(1) if x.ndim > 1 else x
    vozes.append((t, t + len(x)/SR + 0.15, x)); t += len(x)/SR + 0.35
fim = min(T, t + 0.3)
nar = np.zeros(int(T*SR) + SR)
for a, b, x in vozes:
    s = int(a*SR); nar[s:s+len(x)] += x
w.write(f"{tmp}/nar.wav", SR, (np.clip(nar[:int(T*SR)],-1,1)*32767).astype(np.int16))
# legendas sincronizadas com a narracao
dt = ""
for i, ((a, b, _), l) in enumerate(zip(vozes, R["linhas"])):
    open(f"{tmp}/s{i}.txt","w").write(l["pt"])
    dt += f",drawtext=fontfile={FONT}:textfile={tmp}/s{i}.txt:fontsize=58:fontcolor=white:box=1:boxcolor=black@0.65:boxborderw=22:x=(w-text_w)/2:y=1650:enable='between(t,{a-0.1:.2f},{b+0.25:.2f})'"
open(f"{tmp}/t.txt","w").write(R["titulo"])
open(f"{tmp}/t2.txt","w").write("Procure no Roblox!")
vf = (f"[0:v]fps=30,split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=28:3,eq=brightness=-0.1[bg];"
      f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,drawtext=fontfile={FONT}:textfile={tmp}/t.txt:fontsize=72:"
      f"fontcolor=#FFC83D:borderw=5:bordercolor=black:x=(w-text_w)/2:y=150,"
      f"drawtext=fontfile={FONT}:textfile={tmp}/t2.txt:fontsize=44:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=245{dt}[v];"
      f"[1:a]volume=0.5,atrim=0:{T}[m];[2:a]volume=1.4[n];[m][n]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[aout]")
subprocess.run(["ffmpeg","-nostdin","-y","-v","error","-i",R["fonte"],"-stream_loop","-1","-i",f"{AQUI}/musica.wav","-i",f"{tmp}/nar.wav",
  "-filter_complex",vf,"-map","[v]","-map","[aout]","-t",f"{fim:.2f}","-c:v","libx264","-preset","veryfast","-crf","21",
  "-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",R["saida"]],check=True)
print("ok", R["saida"], round(fim,1), "s")
