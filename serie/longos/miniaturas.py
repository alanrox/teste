"""Gera as miniaturas (1280x720) dos vídeos longos com o próprio motor de animação.

Uso: python3 miniaturas.py PASTA_DE_TRABALHO
Padrão da revisão do canal: 3 a 4 palavras grandes, os irmãos, e só o vencedor destacado.
"""
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
MOTOR = os.path.join(AQUI, "..", "motor")
CORES = ["azul", "verde", "amarelo", "laranja"]
APAGADO = "#3f4a63"

MINIATURAS = {
    "02-como-sair-das-dividas": {"txt": "QUEM PAGOU\nMENOS JUROS?", "cores": ["branco", "ouro"], "vencedor": 4, "selo": "SÓ R$ 3.300", "rodape": "SAIR DAS DÍVIDAS"},
    "03-reserva-de-emergencia": {"txt": "ONDE GUARDAR\nA RESERVA?", "cores": ["branco", "ouro"], "vencedor": 4, "selo": "RENDE + SEGURO", "rodape": "RESERVA DE EMERGÊNCIA"},
    "04-juros-compostos": {"txt": "QUEM FICOU\nMILIONÁRIO?", "cores": ["branco", "ouro"], "vencedor": 1, "selo": "R$ 1 MILHÃO", "rodape": "JUROS COMPOSTOS"},
}


def roteiro(m):
    els = [{"tipo": "texto", "txt": m["txt"], "cores": m["cores"], "tam": 150, "alinha": "left", "x": 90, "y": 360, "contorno": True, "anim": "nenhum"},
           {"tipo": "selo", "txt": m["rodape"], "tam": 52, "cor": "vermelho", "x": 470, "y": 700, "anim": "nenhum"}]
    xs = [1180, 1340, 1500]
    outros = [i for i in range(1, 5) if i != m["vencedor"]]
    for x, n in zip(xs, outros):
        els.append({"tipo": "boneco", "cor": APAGADO, "num": n, "x": x, "y": 980, "s": 0.62, "boca": "triste", "anim": "nenhum"})
    v = m["vencedor"]
    els += [{"tipo": "forma", "forma": "circulo", "w": 520, "cor": "rgba(245,179,1,0.18)", "x": 1700, "y": 640, "anim": "nenhum"},
            {"tipo": "boneco", "cor": CORES[v - 1], "num": v, "x": 1700, "y": 900, "s": 1.25, "festa": -5, "boca": "feliz", "anim": "nenhum"},
            {"tipo": "selo", "txt": m["selo"], "tam": 56, "cor": "verde", "x": 1640, "y": 200, "anim": "nenhum"},
            {"tipo": "emoji", "e": "🏆", "x": 1880, "y": 330, "tam": 110, "anim": "nenhum", "rot": 0.2}]
    return {"titulo": "miniatura", "formato": "horizontal", "falas": [{"cena": 0, "fala": "", "legendas": []}],
            "cenas": [{"fundo": "escuro", "els": els}]}


def main():
    trabalho = sys.argv[1]
    for pasta, m in MINIATURAS.items():
        d = os.path.join(trabalho, "mini-" + pasta)
        os.makedirs(d, exist_ok=True)
        tempos = {"duracao": 2.0, "cenas": [0.0], "falas": [{"cena": 0, "s": 0.0, "e": 0.1, "legendas": []}]}
        with open(os.path.join(d, "dados.js"), "w", encoding="utf-8") as f:
            f.write("window.ROTEIRO = " + json.dumps(roteiro(m), ensure_ascii=False) + ";\n")
            f.write("window.TEMPOS = " + json.dumps(tempos) + ";\n")
        q = os.path.join(d, "q")
        subprocess.run(["node", os.path.join(MOTOR, "render.js"), d, q, "x", "1.9"], check=True)
        saida = os.path.join(AQUI, pasta, "miniatura.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(q, "q_001.90.jpg"),
                        "-vf", "crop=1920:1070:0:0,scale=1280:720", "-q:v", "2", saida], check=True)
        print("miniatura:", saida)


if __name__ == "__main__":
    main()
