"""Corta Shorts verticais (1080x1920) a partir dos vídeos longos.

Cada Short = trechos de cenas do longo (no meio da tela, com fundo desfocado),
título no topo, aviso "vídeo completo no canal" embaixo e, no fim, um encerramento
animado com a fala "Segue o Cifranima para ver o que os irmãos fazem no próximo."

Uso: python3 longos/cortes.py            (depois de produzir os longos; precisa de env.sh)
"""
import json
import os
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
SERIE = os.path.dirname(AQUI)
TRABALHO = os.environ["TRABALHO"]
FONTE = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
CORES = ["azul", "verde", "amarelo", "laranja"]

HASHTAGS = "#Shorts #FinançasPessoais #EducaçãoFinanceira #Investimentos #Cifranima"

CORTES = {
    "02-como-sair-das-dividas": {
        "completo": "Como Sair das Dívidas: 4 Irmãos, as Mesmas Dívidas, Só 1 Pagou Pouco Juro",
        "tags": "#Dívidas #CartãoDeCrédito",
        "cortes": [
            {"slug": "a-ordem-que-voce-paga", "cenas": [(0, 0), (4, 4)], "tela": ["A ORDEM IMPORTA:", "QUEM PAGA MENOS?"],
             "titulo": "A ordem em que você paga suas dívidas pode custar milhares de reais",
             "desc": "Quatro irmãos, as mesmas dívidas e quatro jeitos diferentes de pagar: dividir igual, bola de neve, avalanche e troca de dívida."},
            {"slug": "trocar-divida-cara", "cenas": [(5, 5)], "tela": ["TROCAR DÍVIDA", "CARA POR BARATA?"],
             "titulo": "Trocar dívida cara por uma mais barata funciona? A conta mostra",
             "desc": "Mil reais a 12% ao mês viram quase R$ 3.900 em um ano. A 3% ao mês, cerca de R$ 1.430. Isso é portabilidade de dívida, e só funciona com uma condição."},
            {"slug": "quem-saiu-primeiro", "cenas": [(7, 7)], "tela": ["QUEM SAIU PRIMEIRO", "DAS DÍVIDAS?"],
             "titulo": "4 irmãos com as mesmas dívidas: quem saiu primeiro e pagou menos juros?",
             "desc": "De R$ 9.900 a R$ 3.300 de juros, com o mesmo dinheiro por mês. A diferença foi só a estratégia."},
        ],
    },
    "03-reserva-de-emergencia": {
        "completo": "Reserva de Emergência: Quanto Guardar e Onde Deixar (Poupança, Tesouro Selic ou CDB?)",
        "tags": "#ReservaDeEmergência #TesouroSelic",
        "cortes": [
            {"slug": "quanto-guardar", "cenas": [(3, 3)], "tela": ["QUANTO GUARDAR NA", "RESERVA?"],
             "titulo": "Quanto você precisa guardar na reserva de emergência? A conta simples",
             "desc": "Some seus gastos essenciais do mês e multiplique: de 3 a 6 meses com carteira assinada, de 6 a 12 se a renda varia."},
            {"slug": "onde-deixar-10-mil", "cenas": [(5, 6)], "tela": ["R$ 10 MIL:", "ONDE RENDE MAIS?"],
             "titulo": "Conta corrente, poupança, Tesouro Selic ou CDB: onde R$ 10 mil rendem mais?",
             "desc": "Quatro irmãos guardaram R$ 10 mil em lugares diferentes. Depois de um ano, a diferença apareceu."},
            {"slug": "erro-comum-reserva", "cenas": [(7, 7)], "tela": ["O ERRO MAIS COMUM", "COM A RESERVA"],
             "titulo": "O erro mais comum com a reserva de emergência",
             "desc": "Segurança e resgate rápido valem mais que rendimento alto na reserva. Veja por que Tesouro Selic e CDB com liquidez diária estão entre os mais seguros."},
        ],
    },
    "04-juros-compostos": {
        "completo": "Juros Compostos: Como R$ 300 por Mês Viram R$ 1 Milhão (e Por Que o Tempo Importa)",
        "tags": "#JurosCompostos #Investir",
        "cortes": [
            {"slug": "juros-sobre-juros", "cenas": [(2, 2)], "tela": ["JUROS COMPOSTOS", "EM 20 SEGUNDOS"],
             "titulo": "Juros compostos explicados em 20 segundos: juros sobre juros",
             "desc": "Mil reais a 10% ao ano: 100, depois 110, depois 121. O rendimento também passa a render."},
            {"slug": "regra-dos-72", "cenas": [(3, 3)], "tela": ["A REGRA DOS 72", "DOBRA SEU DINHEIRO"],
             "titulo": "A regra dos 72: em quanto tempo seu dinheiro dobra?",
             "desc": "Divida 72 pela taxa ao ano e descubra em quantos anos o dinheiro dobra. A 10% ao ano, 7,2 anos."},
            {"slug": "quem-ficou-milionario", "cenas": [(5, 6)], "tela": ["QUEM FICOU", "MILIONÁRIO?"],
             "titulo": "R$ 300 por mês até os 60: quem dos 4 irmãos ficou milionário?",
             "desc": "Começar aos 25, aos 35 ou aos 45, ou colocar o dobro mais tarde. O tempo ganhou do valor."},
        ],
    },
}


def rodar(*cmd):
    subprocess.run(cmd, check=True)


def outro():
    """Encerramento vertical animado, produzido pelo motor (narração, trilha e efeitos)."""
    pasta = os.path.join(TRABALHO, "cortes", "90-encerramento-short")
    os.makedirs(pasta, exist_ok=True)
    els = [{"tipo": "texto", "txt": "SEGUE O", "tam": 110, "y": 330, "t": 0.1},
           {"tipo": "texto", "txt": "CIFRANIMA", "tam": 150, "cor": "ouro", "contorno": True, "y": 480, "t": 0.25},
           {"tipo": "inscrever", "y": 700, "tam": 60, "t": "1:0.15", "clique": "1:0.55"},
           {"tipo": "emoji", "e": "🔔", "x": 900, "y": 700, "tam": 100, "t": "1:0.65", "balanca": True},
           {"tipo": "selo", "txt": "O QUE ELES FAZEM NO PRÓXIMO?", "tam": 44, "cor": "verde", "y": 1000, "t": "1:0.7"}]
    for i, x in enumerate([180, 420, 660, 900]):
        els.append({"tipo": "boneco", "cor": CORES[i], "num": i + 1, "x": x, "y": 1300, "s": 0.8, "t": 0.15 + 0.08 * i,
                    "festa": f"1:0.3+{0.15 * i:.2f}"})
    rt = {"titulo": "encerramento", "vozes": ["pm_alex"], "velocidade": 1.05, "cauda": 1.0,
          "falas": [{"cena": 0, "fala": "Segue o Cifranima para ver o que os irmãos fazem no próximo.", "vel": 1.1}],
          "cenas": [{"fundo": "escuro", "clima": "final", "els": els}]}
    json.dump(rt, open(os.path.join(pasta, "roteiro.json"), "w"), ensure_ascii=False, indent=1)
    mp4 = os.path.join(pasta, "90-encerramento-short.mp4")
    if not os.path.exists(mp4):
        rodar(os.path.join(SERIE, "motor", "produzir.sh"), pasta)
    return mp4


def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def cortar(video, c, fim):
    t = json.load(open(os.path.join(TRABALHO, video, "tempos.json")))
    ini = t["cenas"] + [t["duracao"]]
    trechos = [(ini[a], ini[b + 1]) for a, b in c["cenas"]]
    f, n = [], len(trechos)
    for k, (s, e) in enumerate(trechos):
        d = e - s
        f.append(f"[0:v]trim={s:.3f}:{e:.3f},setpts=PTS-STARTPTS[v{k}]")
        f.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st={d - 0.35:.3f}:d=0.35[a{k}]")
    f.append("".join(f"[v{k}][a{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca]")
    l1, l2 = (esc(x) for x in c["tela"])
    f.append("[cv]split[x][y]")
    f.append("[x]scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.28[bg]")
    f.append("[y]scale=1080:-2[fg]")
    f.append(
        "[bg][fg]overlay=0:(H-h)/2,"
        f"drawtext=fontfile={FONTE}:text='{l1}':fontsize=82:fontcolor=white:borderw=6:bordercolor=black:x=(w-tw)/2:y=330,"
        f"drawtext=fontfile={FONTE}:text='{l2}':fontsize=82:fontcolor=#f5b301:borderw=6:bordercolor=black:x=(w-tw)/2:y=440,"
        "drawbox=x=190:y=1440:w=700:h=110:color=#e53935@1:t=fill,"
        f"drawtext=fontfile={FONTE}:text='VÍDEO COMPLETO NO CANAL':fontsize=46:fontcolor=white:x=(w-tw)/2:y=1440+(110-th)/2,"
        "setsar=1,fps=30,format=yuv420p[main]")
    f.append("[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[ov]")
    f.append("[ca]aresample=48000,aformat=channel_layouts=stereo[ma]")
    f.append("[1:a]aresample=48000,aformat=channel_layouts=stereo[oa]")
    f.append("[main][ma][ov][oa]concat=n=2:v=1:a=1[v][a]")
    saida_dir = os.path.join(AQUI, video, "shorts")
    os.makedirs(saida_dir, exist_ok=True)
    saida = os.path.join(saida_dir, c["slug"] + ".mp4")
    rodar("ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(AQUI, video, video + ".mp4"), "-i", fim,
          "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
          "-crf", "20", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", saida]))
    return saida, dur


def main():
    fim = outro()
    for video, cfg in CORTES.items():
        md = [f"# Shorts cortados de: {cfg['completo']}\n",
              "Poste depois do vídeo longo. Em cada Short, use **Vídeo relacionado** (no YouTube Studio) apontando para o vídeo completo.\n",
              "Títulos sem hashtags; as hashtags ficam só na descrição.\n"]
        for i, c in enumerate(cfg["cortes"], 1):
            saida, dur = cortar(video, c, fim)
            print(f"{os.path.relpath(saida, SERIE)}  {dur:.1f}s")
            md += [f"\n## Short {i}: `shorts/{c['slug']}.mp4` ({dur:.0f} s)\n",
                   f"**Título:** {c['titulo']}\n",
                   "**Descrição:**\n", "```",
                   c["desc"], "",
                   f"▶ Vídeo completo: {cfg['completo']} (link no vídeo relacionado e no canal).",
                   "Segue o Cifranima: toda semana tem uma decisão nova com os irmãos.", "",
                   f"{HASHTAGS} {cfg['tags']}", "```"]
        open(os.path.join(AQUI, video, "shorts.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
