# -*- coding: utf-8 -*-
"""
Página do giveaway: https://casadatapadaturismo.pt/giveaway

- Só em português e só para quem tem o link: não aparece no menu nem no sitemap.xml,
  e tem "noindex" para o Google não a mostrar nas pesquisas.
- Não faz parte das 4 línguas (pt, en, es, fr), por isso não precisa das mesmas chaves.
- O mesmo texto em PDF está em codigo_git_NOVO/regulamento-giveaway.pdf.
- {IG} é trocado pelo link para o Instagram (@casadatapadaturismo).
"""

G = {
    "meta": (
        "Giveaway: Escapadinha para dois | Casa da Tapada",
        "Regulamento do passatempo da Casa da Tapada no Instagram: 2 noites para 2 pessoas. "
        "Participe até 31 de dezembro de 2026.",
    ),
    "topo": {
        "sobre": "Giveaway",
        "titulo": "Escapadinha para dois",
        "texto": "Regulamento do passatempo no Instagram, de 19 a 31 de dezembro de 2026.",
    },
    # (título, [parágrafos]); uma lista dentro dos parágrafos fica com marcas (•)
    "seccoes": [
        ("1. Organização e duração", [
            "O passatempo é promovido pela Casa da Tapada, através da conta oficial de Instagram {IG}. "
            "Decorre desde a publicação de lançamento, a 19 de dezembro de 2026, até às 23h59 de "
            "31 de dezembro de 2026 (hora de Portugal continental).",
        ]),
        ("2. Prémio", [
            "Uma estadia gratuita de <strong>2 noites consecutivas para 2 pessoas</strong> na Casa da Tapada, "
            "em Atalaia do Campo, Fundão. O prémio não é convertível em dinheiro.",
        ]),
        ("3. Como participar", [
            "A participação é gratuita e destina-se a pessoas com idade igual ou superior a 18 anos. "
            "Para participar, é necessário:",
            [
                "Seguir a conta {IG};",
                "Identificar 3 amigos diferentes num comentário à publicação;",
                "Partilhar a publicação nos stories durante o passatempo e guardar uma captura de ecrã "
                "que permita comprovar a partilha, caso seja vencedor.",
            ],
            "São permitidos vários comentários, sem repetir pessoas identificadas anteriormente. "
            "Basta uma partilha nos stories por participante.",
        ]),
        ("4. Apuramento e anúncio do vencedor", [
            "O vencedor será selecionado por sorteio aleatório entre os comentários válidos e anunciado a "
            "<strong>1 de janeiro de 2027</strong>, através da conta oficial. Será contactado por mensagem "
            "privada para comprovar o cumprimento das regras, incluindo a apresentação da captura de ecrã. "
            "Caso não responda no prazo de 48 horas após o contacto ou não cumpra as condições, será "
            "selecionado outro participante.",
        ]),
        ("5. Utilização da estadia", [
            "A estadia poderá ser usufruída até <strong>13 de maio de 2027</strong>, inclusive (data-limite de "
            "saída), mediante reserva prévia por mensagem privada e disponibilidade do alojamento. São "
            "permitidos fins de semana. Excluem-se épocas festivas (incluindo Carnaval e Páscoa), feriados e "
            "pontes. Os animais de estimação são bem-vindos, mediante indicação na reserva. Não será exigida "
            "caução.",
        ]),
        ("6. Disposições finais", [
            "Os dados dos participantes serão utilizados para gerir o passatempo e atribuir o prémio. "
            "Não serão solicitados pagamentos nem dados bancários para reclamar o prémio. Esta iniciativa "
            "não é patrocinada, administrada, apoiada nem associada ao Instagram; os participantes isentam o "
            "Instagram de responsabilidade pelo passatempo, nos termos legalmente admissíveis.",
        ]),
    ],
    "btn_pdf": "Descarregar o regulamento (PDF)",
    "btn_instagram": "Ir para o Instagram",
    "assinatura": "@casadatapadaturismo · Dezembro de 2026",
}
