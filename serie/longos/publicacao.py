"""Gera publicacao.md (título SEO, descrição com marcações de tempo, tags, hashtags) de cada longo novo.

Os tempos vêm do tempos.json da última produção, então rode depois de produzir.
Uso: python3 longos/publicacao.py   (precisa de env.sh)
"""
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
TRABALHO = os.environ["TRABALHO"]

PADRAO_HASHTAGS = "#Cifranima #EducaçãoFinanceira #FinançasPessoais"

VIDEOS = {
    "02-como-sair-das-dividas": {
        "titulos": ["Como Sair das Dívidas: 4 Irmãos, as Mesmas Dívidas, Só 1 Pagou Pouco Juro",
                    "Bola de Neve ou Avalanche? A Ordem Certa Para Pagar Suas Dívidas",
                    "Como Sair das Dívidas Pagando Menos Juros (Cartão, Cheque Especial e Empréstimo)"],
        "abertura": "Quatro irmãos tinham exatamente as mesmas dívidas: cartão de crédito, cheque especial, empréstimo pessoal e financiamento. Um pagou quase R$ 10 mil de juros; outro, pouco mais de R$ 3 mil. A diferença foi só a ordem em que cada um pagou.",
        "aprende": ["Por que parar de aumentar a dívida vem antes de qualquer estratégia",
                    "Bola de neve x avalanche: qual método paga menos juros",
                    "Como a troca de dívida (portabilidade/consignado) reduz os juros",
                    "A ordem certa, passo a passo, para sair das dívidas"],
        "capitulos": {0: "Mesmas dívidas, resultados diferentes", 2: "As dívidas dos irmãos", 3: "O primeiro passo",
                      4: "4 jeitos de pagar", 5: "Por que trocar dívida ajuda", 7: "Quem pagou menos juros?",
                      8: "A ordem certa", 9: "Resumo"},
        "aviso": "Valores ilustrativos, com taxas fixas e simplificadas. Antes de trocar uma dívida, compare o Custo Efetivo Total (CET) das ofertas.",
        "proximo": "Próximo vídeo: Reserva de Emergência: quanto guardar e onde deixar.",
        "tags": ["como sair das dívidas", "sair das dívidas", "bola de neve dívidas", "método avalanche", "dívida cartão de crédito",
                 "cheque especial", "portabilidade de dívida", "juros do cartão", "organizar dívidas", "educação financeira",
                 "finanças pessoais", "como pagar dívidas", "renegociar dívidas", "Cifranima"],
        "hashtags": "#Dívidas #SairDasDívidas #CartãoDeCrédito",
    },
    "03-reserva-de-emergencia": {
        "titulos": ["Reserva de Emergência: Quanto Guardar e Onde Deixar (Poupança, Tesouro Selic ou CDB?)",
                    "Onde Deixar a Reserva de Emergência? 4 Irmãos, R$ 10 Mil, Só 2 Acertaram",
                    "Reserva de Emergência Para Iniciantes: Quanto Guardar e Onde Investir"],
        "abertura": "Se você perdesse a renda amanhã, quanto tempo aguentaria? Neste vídeo você aprende a calcular quanto guardar na reserva de emergência e vê quatro irmãos deixando R$ 10 mil em lugares diferentes: conta corrente, poupança, Tesouro Selic e CDB com liquidez diária.",
        "aprende": ["O que é (e o que não é) reserva de emergência",
                    "Quanto guardar: 3 a 6 meses de gastos (ou 6 a 12 com renda variável)",
                    "Conta corrente x poupança x Tesouro Selic x CDB: quanto rende cada um",
                    "Segurança (FGC e Tesouro) e o erro mais comum com a reserva",
                    "Como começar na prática, com pouco por mês"],
        "capitulos": {0: "Se a renda parasse amanhã", 2: "O que é a reserva", 3: "Quanto guardar",
                      5: "Onde deixar R$ 10 mil", 6: "Quanto rendeu em 1 ano", 7: "Segurança e o erro comum",
                      8: "Na prática", 9: "Quem fez a melhor escolha?", 10: "Resumo"},
        "aviso": "Rendimentos aproximados, com Selic de 10% ao ano, depois do Imposto de Renda. Taxas mudam; confira as condições atuais antes de investir.",
        "proximo": "Próximo vídeo: Juros compostos: como R$ 300 por mês viram R$ 1 milhão.",
        "tags": ["reserva de emergência", "quanto guardar reserva de emergência", "onde deixar reserva de emergência",
                 "tesouro selic", "cdb liquidez diária", "poupança ou tesouro selic", "fgc", "educação financeira",
                 "finanças pessoais", "investimentos para iniciantes", "renda fixa", "Cifranima"],
        "hashtags": "#ReservaDeEmergência #TesouroSelic #CDB",
    },
    "04-juros-compostos": {
        "titulos": ["Juros Compostos: Como R$ 300 por Mês Viram R$ 1 Milhão (e Por Que o Tempo Importa)",
                    "R$ 300 Por Mês Até os 60: Quem dos 4 Irmãos Ficou Milionário?",
                    "Juros Compostos Explicado do Jeito Mais Simples (com Regra dos 72)"],
        "abertura": "Dá pra juntar R$ 1 milhão guardando R$ 300 por mês? Dá, mas depende de uma coisa que quase ninguém leva a sério: o tempo. Veja juros compostos explicados com conta simples, a regra dos 72 e quatro irmãos que começaram a investir em idades diferentes.",
        "aprende": ["O que são juros compostos (juros sobre juros), com exemplo",
                    "A regra dos 72 para saber em quanto tempo o dinheiro dobra",
                    "Começar aos 25, 35 ou 45: quanto cada um teve aos 60",
                    "Por que dobrar o valor mais tarde não compensa o tempo perdido",
                    "Inflação e como começar na prática"],
        "capitulos": {0: "R$ 1 milhão com R$ 300 por mês?", 2: "O que são juros compostos", 3: "A regra dos 72",
                      5: "4 irmãos, 4 idades", 6: "Quanto cada um tinha aos 60", 7: "Inflação e na prática", 8: "Resumo"},
        "aviso": "Simulação com 0,8% ao mês, aportes mensais e sem descontar inflação e impostos. Não é recomendação de investimento.",
        "proximo": "Próximo vídeo: Renda fixa do zero: Selic, CDI, Tesouro, CDB, LCI e LCA.",
        "tags": ["juros compostos", "o que são juros compostos", "regra dos 72", "como ficar milionário", "investir 300 reais por mês",
                 "quanto investir por mês", "começar a investir cedo", "educação financeira", "finanças pessoais",
                 "investimentos para iniciantes", "juros sobre juros", "Cifranima"],
        "hashtags": "#JurosCompostos #Investimentos #Investir",
    },
}


def mmss(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


def main():
    for video, v in VIDEOS.items():
        t = json.load(open(os.path.join(TRABALHO, video, "tempos.json")))
        cap = [f"{mmss(0 if i == 0 else t['cenas'][i])} {nome}" for i, nome in sorted(v["capitulos"].items())]
        desc = [v["abertura"], "", "Neste vídeo:"] + [f"✅ {x}" for x in v["aprende"]] + [
            "", "⏱️ Capítulos"] + cap + [
            "", "👉 " + v["proximo"],
            "🔔 Se inscreve no Cifranima: toda semana tem uma decisão nova com os irmãos, explicada com desenho e conta simples.",
            "", "⚠️ " + v["aviso"] + " Conteúdo educativo; não é recomendação de investimento.",
            "", f"{v['hashtags']} {PADRAO_HASHTAGS}"]
        md = [f"# Publicação: {video}", "",
              f"Arquivos: `{video}.mp4`, `miniatura.jpg`, `legendas-pt-BR.srt`, Shorts em `shorts/` (ver `shorts.md`).",
              f"Duração: {mmss(t['duracao'])}.", "",
              "## Título (recomendado)", "", v["titulos"][0], "",
              "Alternativas para teste A/B:", ""] + [f"- {x}" for x in v["titulos"][1:]] + [
              "", "## Descrição", "", "```"] + desc + ["```", "",
              "## Tags", "", ", ".join(v["tags"]), "",
              "## Configurações no YouTube Studio", "",
              "- Miniatura: `miniatura.jpg` (1280x720).",
              "- Legendas: enviar `legendas-pt-BR.srt` em Português (Brasil).",
              "- Tela final: os últimos ~20 s têm o lado direito livre. Coloque **Vídeo** (o próximo indicado na fala) no quadro \"PRÓXIMO VÍDEO\" e **Inscrever-se** perto do botão vermelho.",
              "- Cards: um card para o próximo vídeo quando ele for citado no encerramento.",
              "- Público: não é conteúdo para crianças. Categoria: Educação. Idioma: Português (Brasil).",
              "- Fixe um comentário com a pergunta do encerramento para puxar respostas.", ""]
        open(os.path.join(AQUI, video, "publicacao.md"), "w", encoding="utf-8").write("\n".join(md))
        print(video, mmss(t["duracao"]), "|", " / ".join(cap))


if __name__ == "__main__":
    main()
