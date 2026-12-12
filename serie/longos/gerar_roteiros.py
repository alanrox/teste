"""Gera os roteiros dos vídeos longos 02, 03 e 04 a partir de blocos comuns.

Uso: python3 gerar_roteiros.py   (grava longos/NN-nome/roteiro.json)
Cada fala tem "cena"; as referências de tempo "n:f" contam as falas a partir de 1.
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
CORES = ["azul", "verde", "amarelo", "laranja"]
XS4 = [480, 800, 1120, 1440]


class Video:
    def __init__(self, titulo):
        self.rt = {"titulo": titulo, "formato": "horizontal", "vozes": ["pm_alex"], "velocidade": 1.05, "cauda": 2.5,
                   "falas": [], "hud": [], "cenas": []}

    def cena(self, fundo, clima, falas, els, **extra):
        ci = len(self.rt["cenas"])
        refs = []
        for f in falas:
            item = {"cena": ci, "fala": f[0], "legendas": f[1]}
            if len(f) > 2:
                item.update(f[2])
            self.rt["falas"].append(item)
            refs.append(len(self.rt["falas"]))
        cena = {"fundo": fundo, "clima": clima, "els": []}
        cena.update(extra)
        self.rt["cenas"].append(cena)
        cena["els"] = els(*refs) if callable(els) else els
        return refs

    def salvar(self, pasta):
        d = os.path.join(AQUI, pasta)
        os.makedirs(d, exist_ok=True)
        json.dump(self.rt, open(os.path.join(d, "roteiro.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(pasta, len(self.rt["falas"]), "falas,", len(self.rt["cenas"]), "cenas")


# ---------- blocos comuns ----------
def bonecos(y=840, s=0.8, festa=None, t0=0.2):
    out = []
    for i, x in enumerate(XS4):
        el = {"tipo": "boneco", "cor": CORES[i], "num": i + 1, "x": x, "y": y, "s": s, "t": t0 + 0.1 * i}
        if festa:
            el["festa"] = f"{festa}+{0.32 * i:.2f}"
        out.append(el)
    return out


def linha(y, num, emoji_, txt, valor=None, cor_valor="ouro", t=0, tam=46, w=1300):
    els = [{"tipo": "caixa", "w": w, "h": 120, "x": 960, "y": y, "t": t, "som": False},
           {"tipo": "circulo", "num": num, "cor": CORES[(num - 1) % 4] if isinstance(num, int) else "cinza", "r": 36, "x": 960 - w / 2 + 70, "y": y, "t": t}]
    if emoji_:
        els.append({"tipo": "emoji", "e": emoji_, "x": 960 - w / 2 + 170, "y": y, "tam": 76, "t": t})
    els.append({"tipo": "texto", "txt": txt, "alinha": "left", "tam": tam, "x": 960 - w / 2 + 230, "y": y, "t": t, "som": False, "maxW": w - 560 if valor else w - 300})
    if valor:
        els.append({"tipo": "texto", "txt": valor, "tam": tam + 4, "cor": cor_valor, "x": 960 + w / 2 - 170, "y": y, "t": t})
    return els


def cena_canal(v, promessa):
    """Apresenta o canal logo depois do gancho (sem pedir inscrição ainda)."""
    fala = ("Aqui no Cifranima, a gente explica dinheiro com desenho e conta simples, sem economês. Fica até o final: " + promessa[0],
            ["Aqui no Cifranima, a gente explica dinheiro com desenho e conta simples, sem economês.", "Fica até o final: " + promessa[1]])

    def els(f):
        return [
            {"tipo": "texto", "txt": "CIFRANIMA", "tam": 110, "cor": "ouro", "contorno": True, "y": 170, "t": 0.1},
            {"tipo": "etiqueta", "txt": "dinheiro com desenho e conta simples", "tam": 40, "y": 300, "t": f"{f}:0.25"},
            {"tipo": "emoji", "e": "✏️", "x": 640, "y": 470, "tam": 110, "t": f"{f}:0.3", "balanca": True},
            {"tipo": "emoji", "e": "🧮", "x": 960, "y": 470, "tam": 110, "t": f"{f}:0.38"},
            {"tipo": "emoji", "e": "💰", "x": 1280, "y": 470, "tam": 110, "t": f"{f}:0.46", "flutua": True},
        ] + bonecos(festa=f"{f}:0.6")
    return v.cena("claro", "leve", [fala], els)


def cena_like(v):
    """Pedido de like no meio do vídeo, depois de entregar algo útil."""
    return v.cena("escuro", "normal", [
        ("Se isso já clareou alguma coisa pra você, deixa o laique. Isso ajuda o vídeo a chegar em mais gente que está começando.",
         ["Se isso já clareou alguma coisa pra você, deixa o like.", "Isso ajuda o vídeo a chegar em mais gente que está começando."], {"vel": 1.1}),
    ], lambda f: [
        {"tipo": "emoji", "e": "👍", "x": 960, "y": 430, "tam": 260, "t": f"{f}:0.3", "som": "pop", "f": 700,
         "move": [{"t": f"{f}:0.45", "s": 1.15, "dur": 0.25, "som": False}, {"t": f"{f}:0.45+0.25", "s": 1.0, "dur": 0.25, "som": False}]},
        {"tipo": "selo", "txt": "SE AJUDOU, DEIXA O LIKE", "tam": 54, "y": 700, "t": f"{f}:0.35"},
    ])


def cena_encerramento(v, resumo, pergunta, proximo, rotulos):
    """Resumo, pergunta, inscrição com motivo e próximo vídeo. O lado direito fica livre
    para a tela final do YouTube (vídeo sugerido + botão de inscrição)."""
    def els(f1, f2, f3, f4):
        out = [{"tipo": "texto", "txt": "OBRIGADO POR ASSISTIR!", "tam": 60, "x": 560, "y": 110, "t": 0.1},
               {"tipo": "inscrever", "x": 560, "y": 250, "tam": 46, "t": f"{f3}:0.1", "clique": f"{f3}:0.4"},
               {"tipo": "emoji", "e": "🔔", "x": 840, "y": 250, "tam": 90, "t": f"{f3}:0.55", "balanca": True},
               {"tipo": "caixa", "w": 700, "h": 400, "x": 1440, "y": 430, "cor": "rgba(255,255,255,0.06)", "borda": "rgba(255,255,255,0.35)", "t": f"{f4}:0.0", "som": False},
               {"tipo": "texto", "txt": "PRÓXIMO VÍDEO", "tam": 44, "cor": "ouro", "x": 1440, "y": 430, "t": f"{f4}:0.1"}]
        xs = [190, 380, 570, 760]
        for i, x in enumerate(xs):
            out.append({"tipo": "boneco", "cor": CORES[i], "num": i + 1, "x": x, "y": 820, "s": 0.55, "t": 0.2 + 0.1 * i, "festa": f"{f2}:0.4+{0.25 * i:.2f}"})
            out.append({"tipo": "circulo", "num": i + 1, "cor": CORES[i], "r": 34, "x": x, "y": 560, "t": f"{f2}:0.4+{0.25 * i:.2f}"})
            out.append({"tipo": "etiqueta", "txt": rotulos[i], "tam": 22, "x": x, "y": 505, "t": f"{f2}:0.2"})
        out.append({"tipo": "cartao", "titulo": "RESUMO", "icone": "📌", "cor": "verde", "txt": resumo[1][0] if len(resumo[1]) == 1 else " ".join(resumo[1]), "w": 760, "tam": 28, "x": 500, "y": 390, "t": f"{f1}:0.1", "sai": f"{f2}:0.0"})
        return out
    return v.cena("escuro", "final", [
        resumo, pergunta,
        ("Se você quer aprender mais, se inscreve no Cifranima: toda semana tem uma decisão nova com os irmãos.",
         ["Se você quer aprender mais, se inscreve no Cifranima:", "toda semana tem uma decisão nova com os irmãos."]),
        proximo], els, cauda=True)


def placar(inicio, fim, passos):
    return {"tipo": "placar", "x": 1450, "y": 28, "w": 440, "t": inicio, "sai": fim,
            "itens": [{"num": i + 1, "cor": CORES[i], "passos": passos[i]} for i in range(4)]}


# =====================================================================
# 02 — Como sair das dívidas
# =====================================================================
def video_dividas():
    v = Video("Como sair das dívidas")
    v.cena("escuro", "leve", [
        ("Você sabia que a ordem em que você paga as suas dívidas pode te custar milhares de reais?",
         ["Você sabia que a ordem em que você paga as suas dívidas…", "…pode te custar milhares de reais?"]),
        ("Quatro irmãos tinham exatamente as mesmas dívidas. Um pagou quase dez mil reais de juros. Outro, só três mil e trezentos.",
         ["Quatro irmãos tinham exatamente as mesmas dívidas.", "Um pagou quase R$ 10 mil de juros. Outro, só R$ 3.300."]),
        ("Hoje você vai ver o que cada um fez, e qual é a ordem certa pra sair das dívidas.",
         ["Hoje você vai ver o que cada um fez…", "…e qual é a ordem certa pra sair das dívidas."]),
    ], lambda a, b, c: [
        {"tipo": "texto", "txt": "COMO SAIR DAS DÍVIDAS", "tam": 100, "cor": "ouro", "y": 160, "t": 0.1},
        {"tipo": "emoji", "e": "💳", "x": 560, "y": 430, "tam": 150, "t": f"{a}:0.3", "balanca": True},
        {"tipo": "emoji", "e": "🔥", "x": 760, "y": 450, "tam": 120, "t": f"{a}:0.6"},
        {"tipo": "selo", "txt": "R$ 9.900 DE JUROS", "tam": 40, "cor": "vermelho", "x": 1220, "y": 380, "t": f"{b}:0.55"},
        {"tipo": "selo", "txt": "R$ 3.300 DE JUROS", "tam": 40, "cor": "verde", "x": 1220, "y": 480, "t": f"{b}:0.85"},
    ] + bonecos(y=880, s=0.62, t0=0.4), camera=[{"t": 0, "zoom": 1.05, "dur": 12}])

    cena_canal(v, ("no final, você vai ver quem pagou menos juros, e qual é a ordem certa pra pagar.", "no final, você vai ver quem pagou menos juros, e qual é a ordem certa pra pagar."))

    v.cena("escuro", "normal", [
        ("Primeiro, as dívidas. Cada irmão devia em quatro lugares.", ["Primeiro, as dívidas.", "Cada irmão devia em quatro lugares."], {"vel": 1.1}),
        ("Três mil no cartão de crédito, a doze por cento ao mês. Mil e quinhentos no cheque especial, a oito por cento.",
         ["R$ 3.000 no cartão de crédito, a 12% ao mês.", "R$ 1.500 no cheque especial, a 8%."]),
        ("Cinco mil num empréstimo pessoal, a dois e meio por cento. E oito mil no financiamento do carro, a um e meio por cento.",
         ["R$ 5.000 num empréstimo pessoal, a 2,5%.", "E R$ 8.000 no financiamento do carro, a 1,5%."]),
        ("Só de juros, essas dívidas cresciam uns setecentos reais por mês. E o cartão, sozinho, era metade disso.",
         ["Só de juros, essas dívidas cresciam uns R$ 700 por mês.", "E o cartão, sozinho, era metade disso."]),
        ("E cada irmão tinha mil e duzentos reais por mês pra pagar as dívidas.", ["E cada irmão tinha R$ 1.200 por mês pra pagar as dívidas."]),
    ], lambda a, b, c, d, e: [
        {"tipo": "texto", "txt": "AS DÍVIDAS DE CADA IRMÃO", "tam": 64, "y": 120, "t": f"{a}:0.1"},
        *linha(260, "1", "💳", "cartão: R$ 3.000", "12% ao mês", "vermelho", t=f"{b}:0.05"),
        *linha(400, "2", "🏦", "cheque especial: R$ 1.500", "8% ao mês", "vermelho", t=f"{b}:0.55"),
        *linha(540, "3", "💸", "empréstimo: R$ 5.000", "2,5% ao mês", "ouro", t=f"{c}:0.05"),
        *linha(680, "4", "🚗", "financiamento: R$ 8.000", "1,5% ao mês", "ouro", t=f"{c}:0.55"),
        {"tipo": "selo", "txt": "JUROS: ≈ R$ 725 POR MÊS", "tam": 34, "cor": "vermelho", "x": 560, "y": 800, "t": f"{d}:0.3"},
        {"tipo": "selo", "txt": "PARA PAGAR: R$ 1.200 POR MÊS", "tam": 34, "cor": "verde", "x": 1360, "y": 800, "t": f"{e}:0.3"},
    ], impacto=True, capitulo=True)

    v.cena("claro", "normal", [
        ("Antes de qualquer estratégia, os quatro fizeram a mesma coisa: pararam de aumentar a dívida. Guardaram o cartão na gaveta.",
         ["Antes de qualquer estratégia, os quatro fizeram a mesma coisa:", "pararam de aumentar a dívida. Guardaram o cartão na gaveta."]),
        ("Parece óbvio, mas é o erro mais comum: tentar pagar uma dívida enquanto cria outra.",
         ["Parece óbvio, mas é o erro mais comum:", "tentar pagar uma dívida enquanto cria outra."]),
    ], lambda a, b: bonecos(y=860, s=0.78) + [
        {"tipo": "emoji", "e": "💳", "x": 960, "y": 300, "tam": 150, "t": f"{a}:0.6", "move": [{"t": f"{a}:0.8", "y": 520, "s": 0.4, "a": 0, "dur": 0.8, "som": "sopro"}]},
        {"tipo": "emoji", "e": "🗄️", "x": 960, "y": 520, "tam": 150, "t": f"{a}:0.7"},
        {"tipo": "cartao", "titulo": "ERRO COMUM", "icone": "⚠️", "cor": "vermelho", "txt": "Pagar uma dívida enquanto cria outra.", "w": 620, "x": 960, "y": 220, "t": f"{b}:0.3"},
    ])

    est = v.cena("escuro", "normal", [
        ("Agora, cada um escolheu um jeito de pagar.", ["Agora, cada um escolheu um jeito de pagar."], {"vel": 1.1}),
        ("O primeiro dividiu o dinheiro igualmente entre as dívidas, sem prioridade.", ["O primeiro dividiu o dinheiro igualmente entre as dívidas, sem prioridade."]),
        ("O segundo pagou primeiro a menor dívida, pra sentir que estava avançando. Esse método se chama bola de neve.",
         ["O segundo pagou primeiro a menor dívida, pra sentir que estava avançando.", "Esse método se chama bola de neve."]),
        ("O terceiro atacou primeiro a dívida com os juros mais altos: o cartão. Esse método se chama avalanche.",
         ["O terceiro atacou primeiro a dívida com os juros mais altos: o cartão.", "Esse método se chama avalanche."]),
        ("E o quarto foi além: trocou as dívidas caras, do cartão e do cheque especial, por um empréstimo a três por cento ao mês. Depois, seguiu a avalanche.",
         ["E o quarto foi além: trocou as dívidas caras por um empréstimo a 3% ao mês.", "Depois, seguiu a avalanche."]),
    ], lambda a, b, c, d, e: [
        {"tipo": "texto", "txt": "4 JEITOS DE PAGAR", "tam": 72, "x": 720, "y": 120, "t": f"{a}:0.1"},
        *linha(270, 1, "⚖️", "divide igual entre todas", t=f"{b}:0.05", w=1200),
        *linha(420, 2, "⛄", "menor dívida primeiro (bola de neve)", t=f"{c}:0.05", w=1200),
        *linha(570, 3, "🏔️", "juros mais altos primeiro (avalanche)", t=f"{d}:0.05", w=1200),
        *linha(720, 4, "🔄", "troca a dívida cara + avalanche", t=f"{e}:0.05", w=1200),
    ], impacto=True, capitulo=True)

    tr = v.cena("escuro", "normal", [
        ("Por que trocar uma dívida por outra ajuda? Porque juro de doze por cento ao mês é caríssimo. Em um ano, a dívida quase quadruplica.",
         ["Por que trocar uma dívida por outra ajuda?", "Porque 12% ao mês é caríssimo: em um ano, a dívida quase quadruplica."]),
        ("A três por cento ao mês, a mesma dívida cresce bem menos. Isso se chama troca, ou portabilidade de dívida, e dá pra negociar no banco.",
         ["A 3% ao mês, a mesma dívida cresce bem menos.", "Isso se chama troca, ou portabilidade de dívida, e dá pra negociar no banco."]),
        ("Mas atenção: só funciona se você não voltar a usar o cartão.", ["Mas atenção: só funciona se você não voltar a usar o cartão."]),
    ], lambda a, b, c: [
        {"tipo": "texto", "txt": "R$ 1.000 DEVIDOS POR 1 ANO", "tam": 62, "y": 130, "t": f"{a}:0.1"},
        {"tipo": "barras", "x": 960, "y": 760, "w": 800, "h": 460, "valores": [3896, 1426], "max": 4000,
         "cores": ["vermelho", "verde"], "rotulos": ["a 12% ao mês", "a 3% ao mês"], "tamRotulo": 34,
         "ts": [f"{a}:0.55", f"{b}:0.25"], "pre": "R$ ", "textos": ["R$ 3.896", "R$ 1.426"], "tamValor": 50},
        {"tipo": "cartao", "titulo": "ATENÇÃO", "icone": "⚠️", "cor": "vermelho", "txt": "Só funciona se você não voltar a usar o cartão.", "w": 460, "tam": 30, "x": 300, "y": 500, "t": f"{c}:0.1"},
    ])

    cena_like(v)

    res = v.cena("escuro", "final", [
        ("E aí? Quem saiu primeiro das dívidas, e quem pagou menos juros?", ["E aí? Quem saiu primeiro das dívidas, e quem pagou menos juros?"], {"suspense": 1.3, "vel": 1.0}),
        ("O primeiro, que dividiu igual, levou vinte e três meses, e pagou quase dez mil reais de juros.",
         ["O primeiro, que dividiu igual, levou 23 meses…", "…e pagou quase R$ 10 mil de juros."]),
        ("O segundo, com a bola de neve, levou vinte e um meses: sete mil de juros.", ["O segundo, com a bola de neve, levou 21 meses: R$ 7 mil de juros."]),
        ("O terceiro, com a avalanche, vinte meses: seis mil e quatrocentos.", ["O terceiro, com a avalanche, 20 meses: R$ 6.400."]),
        ("E o quarto, que trocou as dívidas caras, saiu em dezoito meses, pagando só três mil e trezentos. Menos da metade do primeiro.",
         ["E o quarto, que trocou as dívidas caras, saiu em 18 meses…", "…pagando só R$ 3.300. Menos da metade do primeiro."]),
    ], lambda a, b, c, d, e: [
        {"tipo": "texto", "txt": "JUROS PAGOS ATÉ QUITAR", "tam": 70, "y": 120, "t": f"{a}:0.1"},
        {"tipo": "barras", "x": 960, "y": 800, "w": 1300, "h": 480, "valores": [9900, 6949, 6378, 3297], "max": 10000,
         "cores": CORES, "rotulos": ["dividiu igual", "bola de neve", "avalanche", "troca + avalanche"], "tamRotulo": 32,
         "ts": [f"{b}:0.3", f"{c}:0.3", f"{d}:0.3", f"{e}:0.3"], "pre": "R$ ", "textos": ["R$ 9.900", "R$ 6.949", "R$ 6.378", "R$ 3.297"], "tamValor": 44},
        {"tipo": "etiqueta", "txt": "23 meses", "tam": 28, "x": 472, "y": 760, "t": f"{b}:0.5"},
        {"tipo": "etiqueta", "txt": "21 meses", "tam": 28, "x": 797, "y": 760, "t": f"{c}:0.5"},
        {"tipo": "etiqueta", "txt": "20 meses", "tam": 28, "x": 1122, "y": 760, "t": f"{d}:0.5"},
        {"tipo": "etiqueta", "txt": "18 meses", "tam": 28, "cor": "verde", "x": 1447, "y": 760, "t": f"{e}:0.5"},
        {"tipo": "boneco", "cor": "laranja", "num": 4, "x": 1447, "y": 535, "s": 0.42, "festa": f"{e}:0.8", "t": f"{e}:0.75"},
    ], impacto=True, camera=[])

    v.cena("escuro", "final", [
        ("Resumindo, a ordem certa é: um, pare de aumentar a dívida. Dois, liste todas, com os juros de cada uma.",
         ["Resumindo, a ordem certa é: 1, pare de aumentar a dívida.", "2, liste todas, com os juros de cada uma."]),
        ("Três, tente trocar as mais caras por uma mais barata. E quatro, pague primeiro a de juros mais altos, sem atrasar as outras.",
         ["3, tente trocar as mais caras por uma mais barata.", "4, pague primeiro a de juros mais altos, sem atrasar as outras."]),
    ], lambda a, b: [
        {"tipo": "texto", "txt": "A ORDEM CERTA", "tam": 76, "cor": "ouro", "y": 120, "t": f"{a}:0.05"},
        *linha(280, 1, "✋", "pare de aumentar a dívida", t=f"{a}:0.15", w=1100),
        *linha(430, 2, "📝", "liste as dívidas e os juros", t=f"{a}:0.6", w=1100),
        *linha(580, 3, "🔄", "troque a cara pela barata", t=f"{b}:0.05", w=1100),
        *linha(730, 4, "🏔️", "pague a de juros mais altos", t=f"{b}:0.5", w=1100),
    ])

    cena_encerramento(v,
        ("Resumindo: pare de aumentar a dívida, liste os juros de cada uma, troque as caras por uma mais barata, e pague primeiro a de juros mais altos.",
         ["Resumindo: pare de aumentar a dívida, liste os juros de cada uma…", "…troque as caras por uma mais barata, e pague primeiro a de juros mais altos."]),
        ("E me conta aqui nos comentários: qual irmão você seria? Um, dois, três ou quatro?",
         ["E me conta nos comentários: qual irmão você seria?", "1, 2, 3 ou 4?"]),
        ("E o próximo vídeo já está aqui do lado: como montar a sua reserva de emergência, pra não voltar pras dívidas. Te vejo lá!",
         ["E o próximo vídeo já está aqui do lado: como montar a sua reserva de emergência…", "…pra não voltar pras dívidas. Te vejo lá!"]),
        ["DIVIDE IGUAL", "BOLA DE NEVE", "AVALANCHE", "TROCA"])
    v.rt["hud"].append(placar(f"{tr[0]}:0.0", f"{res[0]}:0-0.4", [[{"t": f"{est[1]}:0.3", "txt": "divide igual"}], [{"t": f"{est[2]}:0.3", "txt": "bola de neve"}],
                                                     [{"t": f"{est[3]}:0.3", "txt": "avalanche"}], [{"t": f"{est[4]}:0.5", "txt": "troca + avalanche"}]]))
    v.salvar("02-como-sair-das-dividas")


# =====================================================================
# 03 — Reserva de emergência
# =====================================================================
def video_reserva():
    v = Video("Reserva de emergência na prática")
    v.cena("escuro", "leve", [
        ("Imagina perder o emprego amanhã. Quanto tempo você aguentaria pagando as contas?",
         ["Imagina perder o emprego amanhã.", "Quanto tempo você aguentaria pagando as contas?"]),
        ("A resposta está na reserva de emergência. Hoje você vai ver quanto guardar, e onde deixar esse dinheiro rendendo, sem correr risco.",
         ["A resposta está na reserva de emergência.", "Hoje você vai ver quanto guardar, e onde deixar esse dinheiro rendendo, sem correr risco."]),
    ], lambda a, b: [
        {"tipo": "texto", "txt": "RESERVA DE EMERGÊNCIA", "tam": 96, "cor": "ouro", "y": 160, "t": 0.1},
        {"tipo": "emoji", "e": "💼", "x": 700, "y": 440, "tam": 160, "t": f"{a}:0.15"},
        {"tipo": "xis", "r": 70, "x": 700, "y": 440, "t": f"{a}:0.4"},
        {"tipo": "emoji", "e": "⏳", "x": 960, "y": 450, "tam": 150, "t": f"{a}:0.7", "balanca": True},
        {"tipo": "emoji", "e": "🛟", "x": 1220, "y": 450, "tam": 160, "t": f"{b}:0.15", "gira": 0.3},
        {"tipo": "boneco", "cor": "cinza", "x": 960, "y": 880, "s": 0.7, "olhar": True, "boca": "triste", "t": 0.3},
    ], camera=[{"t": 0, "zoom": 1.05, "dur": 12}])

    cena_canal(v, ("no final, você vai saber exatamente quanto guardar, e onde a sua reserva rende mais.", "no final, você vai saber exatamente quanto guardar, e onde a sua reserva rende mais."))

    v.cena("escuro", "normal", [
        ("Reserva de emergência é um dinheiro separado só pra imprevistos: perder o emprego, uma doença, o carro quebrar.",
         ["Reserva de emergência é um dinheiro separado só pra imprevistos:", "perder o emprego, uma doença, o carro quebrar."]),
        ("Ela não é pra viagem, nem pra investir em ações. A função dela é te proteger, e estar disponível na hora que você precisar.",
         ["Ela não é pra viagem, nem pra investir em ações.", "A função dela é te proteger, e estar disponível na hora que você precisar."]),
    ], lambda a, b: [
        {"tipo": "emoji", "e": "🛟", "x": 960, "y": 300, "tam": 200, "t": f"{a}:0.1", "gira": 0.25},
        {"tipo": "emoji", "e": "💼", "x": 640, "y": 560, "tam": 120, "t": f"{a}:0.55"},
        {"tipo": "emoji", "e": "🏥", "x": 960, "y": 560, "tam": 120, "t": f"{a}:0.7"},
        {"tipo": "emoji", "e": "🔧", "x": 1280, "y": 560, "tam": 120, "t": f"{a}:0.85"},
        {"tipo": "cartao", "titulo": "NÃO É PARA", "icone": "🚫", "cor": "vermelho", "txt": "viagem, compras ou investir em ações", "w": 560, "tam": 32, "x": 600, "y": 760, "t": f"{b}:0.15"},
        {"tipo": "cartao", "titulo": "É PARA", "icone": "✅", "cor": "verde", "txt": "te proteger e estar disponível na hora", "w": 560, "tam": 32, "x": 1320, "y": 760, "t": f"{b}:0.6"},
    ], impacto=True, capitulo=True)

    v.cena("escuro", "normal", [
        ("Quanto guardar? A conta é simples: some quanto você gasta por mês com o essencial.",
         ["Quanto guardar? A conta é simples:", "some quanto você gasta por mês com o essencial."], {"vel": 1.08}),
        ("Se você tem carteira assinada, guarde de três a seis meses desses gastos. Se é autônomo, ou tem renda que varia, o ideal é de seis a doze meses.",
         ["Se você tem carteira assinada, guarde de 3 a 6 meses desses gastos.", "Se é autônomo, ou tem renda que varia, o ideal é de 6 a 12 meses."]),
        ("Por exemplo: quem gasta três mil por mês, com carteira assinada, precisa de nove a dezoito mil reais.",
         ["Por exemplo: quem gasta R$ 3.000 por mês, com carteira assinada…", "…precisa de R$ 9 mil a R$ 18 mil."]),
        ("Parece muito? Não precisa juntar de uma vez. Comece com um mês de gastos, e vá aumentando.",
         ["Parece muito? Não precisa juntar de uma vez.", "Comece com um mês de gastos, e vá aumentando."]),
    ], lambda a, b, c, d: [
        {"tipo": "texto", "txt": "QUANTO GUARDAR?", "tam": 80, "y": 130, "t": f"{a}:0.05"},
        {"tipo": "selo", "txt": "CARTEIRA ASSINADA: 3 A 6 MESES", "tam": 38, "cor": "azul", "x": 560, "y": 290, "t": f"{b}:0.2"},
        {"tipo": "selo", "txt": "AUTÔNOMO: 6 A 12 MESES", "tam": 38, "cor": "laranja", "x": 1340, "y": 290, "t": f"{b}:0.65"},
        {"tipo": "caixa", "w": 900, "h": 260, "x": 960, "y": 530, "t": f"{c}:0.05", "som": False},
        {"tipo": "conta", "linhas": ["gasto essencial: R$ 3.000 por mês", "× 3 a 6 meses", "= R$ 9 mil a R$ 18 mil"], "ts": [f"{c}:0.15", f"{c}:0.5", f"{c}:0.8"], "tam": 46, "x": 960, "y": 530},
        {"tipo": "cartao", "titulo": "DICA", "icone": "💡", "cor": "verde", "txt": "Comece com 1 mês de gastos e vá aumentando.", "w": 640, "tam": 32, "x": 960, "y": 790, "t": f"{d}:0.4"},
    ])

    cena_like(v)

    onde = v.cena("cidade", "normal", [
        ("Agora, onde deixar esse dinheiro? Quatro irmãos tinham dez mil reais de reserva. Cada um guardou num lugar.",
         ["Agora, onde deixar esse dinheiro?", "Quatro irmãos tinham R$ 10 mil de reserva. Cada um guardou num lugar."], {"vel": 1.08}),
        ("O primeiro deixou na conta corrente. O segundo, na poupança.", ["O primeiro deixou na conta corrente. O segundo, na poupança."]),
        ("O terceiro colocou no Tesouro Selic. E o quarto, num cê dê bê de liquidez diária, que paga cem por cento do cê dê i.",
         ["O terceiro colocou no Tesouro Selic.", "E o quarto, num CDB de liquidez diária, que paga 100% do CDI."]),
    ], lambda a, b, c: bonecos(y=880, s=0.8) + [
        {"tipo": "selo", "txt": "R$ 10 MIL DE RESERVA", "tam": 50, "x": 960, "y": 140, "t": f"{a}:0.5"},
        {"tipo": "emoji", "e": "🏦", "x": 480, "y": 520, "tam": 110, "t": f"{b}:0.1"},
        {"tipo": "etiqueta", "txt": "CONTA CORRENTE", "tam": 28, "x": 480, "y": 420, "t": f"{b}:0.1"},
        {"tipo": "emoji", "e": "🐷", "x": 800, "y": 520, "tam": 110, "t": f"{b}:0.6"},
        {"tipo": "etiqueta", "txt": "POUPANÇA", "tam": 28, "x": 800, "y": 420, "t": f"{b}:0.6"},
        {"tipo": "emoji", "e": "🏛️", "x": 1120, "y": 520, "tam": 110, "t": f"{c}:0.1"},
        {"tipo": "etiqueta", "txt": "TESOURO SELIC", "tam": 28, "x": 1120, "y": 420, "t": f"{c}:0.1"},
        {"tipo": "emoji", "e": "📈", "x": 1440, "y": 520, "tam": 110, "t": f"{c}:0.55"},
        {"tipo": "etiqueta", "txt": "CDB 100% CDI", "tam": 28, "x": 1440, "y": 420, "t": f"{c}:0.55"},
    ], impacto=True, capitulo=True)

    v.cena("escuro", "normal", [
        ("Os quatro podiam sacar o dinheiro quando quisessem. Mas veja quanto cada um tinha depois de um ano, com a Selic a dez por cento.",
         ["Os quatro podiam sacar o dinheiro quando quisessem.", "Mas veja quanto cada um tinha depois de um ano, com a Selic a 10%."]),
        ("Na conta corrente: os mesmos dez mil. Não rendeu nada.", ["Na conta corrente: os mesmos R$ 10 mil. Não rendeu nada."]),
        ("Na poupança: cerca de dez mil, seiscentos e cinquenta. Ela é isenta de imposto, mas rende menos.",
         ["Na poupança: cerca de R$ 10.650.", "Ela é isenta de imposto, mas rende menos."]),
        ("No Tesouro Selic e no cê dê bê: cerca de dez mil, oitocentos e vinte e cinco, já descontado o imposto de renda.",
         ["No Tesouro Selic e no CDB: cerca de R$ 10.825…", "…já descontado o Imposto de Renda."]),
    ], lambda a, b, c, d: [
        {"tipo": "texto", "txt": "DEPOIS DE 1 ANO", "tam": 76, "y": 120, "t": f"{a}:0.1"},
        {"tipo": "barras", "x": 960, "y": 800, "w": 1300, "h": 460, "valores": [10000, 10650, 10825, 10825], "min": 9500, "max": 11000,
         "cores": CORES, "rotulos": ["conta corrente", "poupança", "Tesouro Selic", "CDB 100% CDI"], "tamRotulo": 32,
         "ts": [f"{b}:0.3", f"{c}:0.3", f"{d}:0.3", f"{d}:0.45"], "pre": "R$ ", "textos": ["R$ 10.000", "R$ 10.650", "R$ 10.825", "R$ 10.825"], "tamValor": 44},
    ])

    v.cena("escuro", "normal", [
        ("E a segurança? O Tesouro Selic é garantido pelo governo federal. O cê dê bê, pelo éfe gê cê, até duzentos e cinquenta mil reais por pessoa, em cada banco.",
         ["E a segurança? O Tesouro Selic é garantido pelo governo federal.", "O CDB, pelo FGC, até R$ 250 mil por pessoa, em cada banco."]),
        ("Os dois estão entre os investimentos mais seguros do país. E o dinheiro cai na conta no mesmo dia, ou no dia útil seguinte.",
         ["Os dois estão entre os investimentos mais seguros do país.", "E o dinheiro cai na conta no mesmo dia, ou no dia útil seguinte."]),
        ("Um erro comum é colocar a reserva em ações, ou em fundos com resgate demorado. Na hora da emergência, o dinheiro pode estar valendo menos, ou preso.",
         ["Um erro comum é colocar a reserva em ações, ou em fundos com resgate demorado.", "Na hora da emergência, o dinheiro pode estar valendo menos, ou preso."]),
    ], lambda a, b, c: [
        {"tipo": "predio", "txt": "GOVERNO", "governo": True, "x": 520, "y": 640, "s": 0.7, "t": f"{a}:0.05"},
        {"tipo": "etiqueta", "txt": "Tesouro Selic", "tam": 32, "cor": "azul", "x": 520, "y": 700, "t": f"{a}:0.2"},
        {"tipo": "escudo", "txt": "FGC", "s": 0.75, "x": 1360, "y": 430, "t": f"{a}:0.55"},
        {"tipo": "etiqueta", "txt": "CDB: até R$ 250 mil", "tam": 32, "cor": "verde", "x": 1360, "y": 700, "t": f"{a}:0.7"},
        {"tipo": "selo", "txt": "SAQUE NO MESMO DIA OU NO SEGUINTE", "tam": 36, "cor": "ciano", "x": 940, "y": 120, "t": f"{b}:0.6"},
        {"tipo": "cartao", "titulo": "ERRO COMUM", "icone": "⚠️", "cor": "vermelho", "txt": "Reserva em ações ou em fundo com resgate demorado.", "w": 500, "tam": 30, "x": 960, "y": 560, "t": f"{c}:0.1"},
    ])

    v.cena("claro", "normal", [
        ("Na prática: use o aplicativo do seu banco, ou de uma corretora, procure Tesouro Selic, ou cê dê bê de liquidez diária com cem por cento do cê dê i, e programe um valor todo mês.",
         ["Na prática: use o app do seu banco ou de uma corretora…", "…procure Tesouro Selic, ou CDB de liquidez diária com 100% do CDI, e programe um valor todo mês."]),
        ("Com quinhentos reais por mês, uma reserva de nove mil fica pronta em cerca de um ano e meio.",
         ["Com R$ 500 por mês, uma reserva de R$ 9 mil fica pronta em cerca de um ano e meio."]),
    ], lambda a, b: [
        {"tipo": "cartao", "titulo": "NA PRÁTICA", "icone": "📱", "cor": "verde",
         "txt": "1. Abra o app do banco ou da corretora\n2. Procure Tesouro Selic ou CDB com liquidez diária\n3. Programe um valor todo mês", "w": 820, "tam": 34, "x": 960, "y": 250, "t": f"{a}:0.1"},
        {"tipo": "caixa", "w": 760, "h": 220, "x": 960, "y": 620, "cor": "rgba(8,12,28,0.85)", "t": f"{b}:0.05", "som": False},
        {"tipo": "grade", "n": 18, "cols": 9, "cel": 52, "gap": 10, "corA": "verde", "x": 960, "y": 600, "t": f"{b}:0.2", "passo": 0.08},
        {"tipo": "etiqueta", "txt": "18 meses × R$ 500 = R$ 9.000", "tam": 32, "x": 960, "y": 700, "t": f"{b}:0.6"},
    ])

    res = v.cena("escuro", "final", [
        ("Então, quem fez a melhor escolha?", ["Então, quem fez a melhor escolha?"], {"suspense": 1.3, "vel": 1.0}),
        ("O terceiro e o quarto: o dinheiro rendeu, ficou seguro, e estava disponível na hora. O segundo ficou no meio do caminho. E o primeiro perdeu pra inflação.",
         ["O terceiro e o quarto: o dinheiro rendeu, ficou seguro, e estava disponível na hora.", "O segundo ficou no meio do caminho. E o primeiro perdeu pra inflação."]),
    ], lambda a, b: bonecos(y=840, s=0.8) + [
        {"tipo": "texto", "txt": "A MELHOR ESCOLHA", "tam": 80, "cor": "ouro", "y": 140, "t": f"{a}:0.2"},
        {"tipo": "ok", "r": 50, "x": 1120, "y": 470, "t": f"{b}:0.15"},
        {"tipo": "ok", "r": 50, "x": 1440, "y": 470, "t": f"{b}:0.2"},
        {"tipo": "etiqueta", "txt": "no meio do caminho", "tam": 28, "cor": "ouro", "x": 800, "y": 470, "t": f"{b}:0.62"},
        {"tipo": "xis", "r": 46, "x": 480, "y": 470, "t": f"{b}:0.85"},
    ], impacto=True)

    cena_encerramento(v,
        ("Resumindo: guarde de três a seis meses dos seus gastos, num lugar seguro, que rende e que dá pra sacar na hora, como o Tesouro Selic ou um cê dê bê de liquidez diária.",
         ["Resumindo: guarde de 3 a 6 meses dos seus gastos, num lugar seguro, que rende e dá pra sacar na hora…", "…como o Tesouro Selic ou um CDB de liquidez diária."]),
        ("E me conta aqui nos comentários: onde está a sua reserva hoje? Um, dois, três ou quatro?",
         ["E me conta nos comentários: onde está a sua reserva hoje?", "1, 2, 3 ou 4?"]),
        ("E o próximo vídeo já está aqui do lado: juros compostos, e por que quem começa cedo chega mais longe. Te vejo lá!",
         ["E o próximo vídeo já está aqui do lado: juros compostos, e por que quem começa cedo chega mais longe.", "Te vejo lá!"]),
        ["CONTA", "POUPANÇA", "TESOURO SELIC", "CDB 100% CDI"])
    v.rt["hud"].append(placar(f"{onde[0]}:0.0", f"{res[0]}:0-0.4", [[{"t": f"{onde[1]}:0.2", "txt": "conta corrente"}], [{"t": f"{onde[1]}:0.65", "txt": "poupança"}],
                                                     [{"t": f"{onde[2]}:0.2", "txt": "Tesouro Selic"}], [{"t": f"{onde[2]}:0.6", "txt": "CDB 100% do CDI"}]]))
    v.salvar("03-reserva-de-emergencia")


# =====================================================================
# 04 — Juros compostos
# =====================================================================
def video_juros():
    v = Video("Juros compostos")
    v.cena("escuro", "leve", [
        ("Dá pra juntar um milhão de reais guardando só trezentos por mês?", ["Dá pra juntar R$ 1 milhão guardando só R$ 300 por mês?"]),
        ("Dá. Mas depende de uma coisa que quase ninguém leva a sério: o tempo. Hoje você vai entender juros compostos de verdade, com contas simples.",
         ["Dá. Mas depende de uma coisa que quase ninguém leva a sério: o tempo.", "Hoje você vai entender juros compostos de verdade, com contas simples."]),
    ], lambda a, b: [
        {"tipo": "texto", "txt": "R$ 300 POR MÊS =\nR$ 1 MILHÃO?", "cores": ["branco", "ouro"], "tam": 96, "y": 230, "t": 0.1},
        {"tipo": "emoji", "e": "⏳", "x": 960, "y": 560, "tam": 170, "t": f"{b}:0.3", "balanca": True},
        {"tipo": "emoji", "e": "💰", "x": 1250, "y": 580, "tam": 130, "t": f"{a}:0.6", "flutua": True},
        {"tipo": "boneco", "cor": "cinza", "x": 660, "y": 880, "s": 0.7, "olhar": True, "t": 0.3},
    ], camera=[{"t": 0, "zoom": 1.05, "dur": 12}])

    cena_canal(v, ("você vai ver quanto cada irmão juntou, e por que o tempo vale mais que o dinheiro.", "você vai ver quanto cada irmão juntou, e por que o tempo vale mais que o dinheiro."))

    v.cena("escuro", "normal", [
        ("Primeiro, o que são juros compostos. Imagine mil reais rendendo dez por cento ao ano.",
         ["Primeiro, o que são juros compostos.", "Imagine R$ 1.000 rendendo 10% ao ano."], {"vel": 1.08}),
        ("No primeiro ano, eles rendem cem reais. Você fica com mil e cem.", ["No primeiro ano, eles rendem R$ 100.", "Você fica com R$ 1.100."]),
        ("No segundo ano, os dez por cento são sobre mil e cem. Rendem cento e dez. Você fica com mil, duzentos e dez.",
         ["No segundo ano, os 10% são sobre R$ 1.100. Rendem R$ 110.", "Você fica com R$ 1.210."]),
        ("No terceiro, rendem cento e vinte e um. O rendimento também passa a render. Isso se chama juros compostos.",
         ["No terceiro, rendem R$ 121. O rendimento também passa a render.", "Isso se chama juros compostos."]),
    ], lambda a, b, c, d: [
        {"tipo": "texto", "txt": "R$ 1.000 A 10% AO ANO", "tam": 70, "y": 120, "t": f"{a}:0.4"},
        {"tipo": "barras", "x": 960, "y": 800, "w": 1200, "h": 460, "valores": [1000, 1100, 1210, 1331], "min": 600, "max": 1400,
         "cores": ["cinza", "azul", "verde", "ouro"], "rotulos": ["início", "ano 1", "ano 2", "ano 3"], "tamRotulo": 34,
         "ts": [f"{a}:0.8", f"{b}:0.4", f"{c}:0.55", f"{d}:0.1"], "pre": "R$ ", "textos": ["R$ 1.000", "R$ 1.100", "R$ 1.210", "R$ 1.331"], "tamValor": 46},
        {"tipo": "etiqueta", "txt": "+100", "tam": 30, "cor": "verde", "x": 810, "y": 430, "t": f"{b}:0.3"},
        {"tipo": "etiqueta", "txt": "+110", "tam": 30, "cor": "verde", "x": 1110, "y": 365, "t": f"{c}:0.45"},
        {"tipo": "etiqueta", "txt": "+121", "tam": 30, "cor": "verde", "x": 1410, "y": 295, "t": f"{d}:0.05"},
        {"tipo": "selo", "txt": "JUROS SOBRE JUROS", "tam": 44, "x": 500, "y": 220, "t": f"{d}:0.6", "brilho": True},
    ], impacto=True, capitulo=True)

    v.cena("escuro", "normal", [
        ("Tem um truque pra calcular isso de cabeça: a regra dos setenta e dois.", ["Tem um truque pra calcular isso de cabeça: a regra dos 72."]),
        ("Divida setenta e dois pela taxa ao ano. O resultado é quantos anos o dinheiro leva pra dobrar.",
         ["Divida 72 pela taxa ao ano.", "O resultado é quantos anos o dinheiro leva pra dobrar."]),
        ("A dez por cento ao ano, setenta e dois dividido por dez dá sete vírgula dois. Em uns sete anos, o dinheiro dobra. E em catorze, quadruplica.",
         ["A 10% ao ano, 72 ÷ 10 = 7,2.", "Em uns 7 anos, o dinheiro dobra. E em 14, quadruplica."]),
    ], lambda a, b, c: [
        {"tipo": "selo", "txt": "REGRA DOS 72", "tam": 80, "y": 150, "t": f"{a}:0.5", "brilho": True},
        {"tipo": "conta", "linhas": ["72 ÷ taxa ao ano", "= anos para dobrar"], "ts": [f"{b}:0.2", f"{b}:0.6"], "tam": 50, "x": 960, "y": 340},
        {"tipo": "nota", "w": 200, "txt": "R$ 1.000", "x": 420, "y": 640, "t": f"{c}:0.45"},
        {"tipo": "seta", "de": [560, 640], "para": [780, 640], "cor": "ouro", "t": f"{c}:0.55", "dur": 0.5},
        {"tipo": "etiqueta", "txt": "7 anos", "tam": 30, "x": 670, "y": 580, "t": f"{c}:0.55"},
        {"tipo": "nota", "w": 240, "txt": "R$ 2.000", "x": 930, "y": 640, "t": f"{c}:0.65"},
        {"tipo": "seta", "de": [1090, 640], "para": [1310, 640], "cor": "ouro", "t": f"{c}:0.8", "dur": 0.5},
        {"tipo": "etiqueta", "txt": "14 anos", "tam": 30, "x": 1200, "y": 580, "t": f"{c}:0.8"},
        {"tipo": "nota", "w": 280, "txt": "R$ 4.000", "x": 1480, "y": 640, "t": f"{c}:0.9"},
    ])

    cena_like(v)

    irm = v.cena("cidade", "normal", [
        ("Agora, a história. Quatro irmãos decidiram investir até os sessenta anos, rendendo dez por cento ao ano.",
         ["Agora, a história.", "Quatro irmãos decidiram investir até os 60 anos, rendendo 10% ao ano."], {"vel": 1.08}),
        ("O primeiro começou aos vinte e cinco, com trezentos reais por mês. O segundo, aos trinta e cinco. E o terceiro, aos quarenta e cinco, também com trezentos.",
         ["O primeiro começou aos 25, com R$ 300 por mês.", "O segundo, aos 35. E o terceiro, aos 45, também com R$ 300."]),
        ("O quarto também começou aos quarenta e cinco. Mas, pra compensar, colocou o dobro: seiscentos por mês.",
         ["O quarto também começou aos 45.", "Mas, pra compensar, colocou o dobro: R$ 600 por mês."]),
    ], lambda a, b, c: bonecos(y=880, s=0.8) + [
        {"tipo": "selo", "txt": "ATÉ OS 60 ANOS · 10% AO ANO", "tam": 46, "x": 960, "y": 140, "t": f"{a}:0.5"},
        {"tipo": "etiqueta", "txt": "AOS 25 · R$ 300", "tam": 28, "x": 480, "y": 520, "t": f"{b}:0.2"},
        {"tipo": "etiqueta", "txt": "AOS 35 · R$ 300", "tam": 28, "x": 800, "y": 520, "t": f"{b}:0.55"},
        {"tipo": "etiqueta", "txt": "AOS 45 · R$ 300", "tam": 28, "x": 1120, "y": 520, "t": f"{b}:0.8"},
        {"tipo": "etiqueta", "txt": "AOS 45 · R$ 600", "tam": 28, "cor": "laranja", "x": 1440, "y": 520, "t": f"{c}:0.7"},
    ], impacto=True, capitulo=True)

    res = v.cena("escuro", "final", [
        ("Aos sessenta anos, quanto cada um tinha?", ["Aos 60 anos, quanto cada um tinha?"], {"suspense": 1.3, "vel": 1.0}),
        ("O terceiro, que começou aos quarenta e cinco, tinha cento e vinte mil.", ["O terceiro, que começou aos 45, tinha R$ 120 mil."]),
        ("O quarto, que colocou o dobro, chegou a duzentos e quarenta mil. Dobrou o esforço, dobrou o resultado.",
         ["O quarto, que colocou o dobro, chegou a R$ 240 mil.", "Dobrou o esforço, dobrou o resultado."]),
        ("O segundo, que começou dez anos antes, tinha trezentos e setenta mil, guardando menos que o quarto.",
         ["O segundo, que começou dez anos antes, tinha R$ 370 mil…", "…guardando menos que o quarto."]),
        ("E o primeiro passou de um milhão. Do próprio bolso, saíram só cento e vinte e seis mil. O resto foram juros sobre juros.",
         ["E o primeiro passou de R$ 1 milhão.", "Do próprio bolso, saíram só R$ 126 mil. O resto foram juros sobre juros."]),
    ], lambda a, b, c, d, e: [
        {"tipo": "texto", "txt": "AOS 60 ANOS", "tam": 80, "cor": "ouro", "y": 120, "t": f"{a}:0.2"},
        {"tipo": "barras", "x": 960, "y": 820, "w": 1300, "h": 520, "valores": [1027758, 371941, 119872, 239744], "max": 1050000,
         "cores": CORES, "rotulos": ["desde os 25", "desde os 35", "desde os 45", "45, o dobro"], "tamRotulo": 32,
         "ts": [f"{e}:0.15", f"{d}:0.2", f"{b}:0.25", f"{c}:0.25"], "pre": "R$ ", "suf": " mil", "div": 1000,
         "textos": ["R$ 1,03 mi", "R$ 372 mil", "R$ 120 mil", "R$ 240 mil"], "tamValor": 44},
        {"tipo": "etiqueta", "txt": "do bolso: R$ 126 mil", "tam": 28, "cor": "ouro", "x": 472, "y": 600, "t": f"{e}:0.6"},
        {"tipo": "boneco", "cor": "azul", "num": 1, "x": 472, "y": 220, "s": 0.4, "festa": f"{e}:0.4", "t": f"{e}:0.35"},
    ], impacto=True)

    v.cena("escuro", "normal", [
        ("Um detalhe importante: esses valores não descontam a inflação. Em dinheiro de hoje, valem menos. Mas a lição continua: quem começa antes, chega mais longe.",
         ["Um detalhe importante: esses valores não descontam a inflação.", "Em dinheiro de hoje, valem menos. Mas quem começa antes, chega mais longe."]),
        ("Na prática, não espere ter muito dinheiro pra começar. Comece com o que der, mesmo que seja pouco, e aumente quando puder.",
         ["Na prática, não espere ter muito dinheiro pra começar.", "Comece com o que der, mesmo que seja pouco, e aumente quando puder."]),
        ("E não interrompa no meio do caminho. Os juros compostos fazem mais efeito no final, como uma bola de neve, que cresce mais rápido quanto maior ela fica.",
         ["E não interrompa no meio do caminho. Os juros compostos fazem mais efeito no final…", "…como uma bola de neve, que cresce mais rápido quanto maior ela fica."]),
    ], lambda a, b, c: [
        {"tipo": "cartao", "titulo": "ATENÇÃO", "icone": "🎈", "cor": "vermelho", "txt": "Os valores não descontam a inflação. Em dinheiro de hoje, valem menos.", "w": 760, "tam": 32, "x": 960, "y": 200, "t": f"{a}:0.15"},
        {"tipo": "cartao", "titulo": "NA PRÁTICA", "icone": "🌱", "cor": "verde", "txt": "Comece com o que der e aumente quando puder.", "w": 640, "tam": 32, "x": 600, "y": 520, "t": f"{b}:0.15"},
        {"tipo": "forma", "forma": "circulo", "w": 90, "cor": "#f1f5f9", "borda": "#cbd5e1", "x": 1350, "y": 560, "t": f"{c}:0.3",
         "move": [{"t": f"{c}:0.4", "s": 3.0, "dur": 2.2, "som": "subida"}]},
        {"tipo": "etiqueta", "txt": "cresce mais rápido no final", "tam": 30, "x": 1350, "y": 800, "t": f"{c}:0.6"},
    ])

    cena_encerramento(v,
        ("Resumindo: juros compostos são juros sobre juros, e o ingrediente mais importante é o tempo. Quanto antes você começa, menos precisa guardar.",
         ["Resumindo: juros compostos são juros sobre juros, e o ingrediente mais importante é o tempo.", "Quanto antes você começa, menos precisa guardar."]),
        ("E me conta aqui nos comentários: com quantos anos você começou a investir? Ou vai começar hoje?",
         ["E me conta nos comentários: com quantos anos você começou a investir?", "Ou vai começar hoje?"]),
        ("E o próximo vídeo já está aqui do lado: a renda fixa do zero, com Selic, cê dê i e Tesouro. Te vejo lá!",
         ["E o próximo vídeo já está aqui do lado: a renda fixa do zero, com Selic, CDI e Tesouro.", "Te vejo lá!"]),
        ["AOS 25", "AOS 35", "AOS 45", "45 · DOBRO"])
    v.rt["hud"].append(placar(f"{irm[0]}:0.0", f"{res[0]}:0-0.4", [[{"t": f"{irm[1]}:0.25", "txt": "aos 25 · R$ 300"}], [{"t": f"{irm[1]}:0.55", "txt": "aos 35 · R$ 300"}],
                                                     [{"t": f"{irm[1]}:0.8", "txt": "aos 45 · R$ 300"}], [{"t": f"{irm[2]}:0.7", "txt": "aos 45 · R$ 600"}]]))
    v.salvar("04-juros-compostos")


if __name__ == "__main__":
    video_dividas()
    video_reserva()
    video_juros()
