"""core/perguntas.py - Perguntas do formulário e ligação com as colunas do score.

Cada pergunta objetiva é:  chave -> (texto, coluna_no_score.py)

Baseado no notebook `AGENTE_IA_fit_cultural.ipynb` e na planilha da
1ª Fase do Fit Cultural 2026 (`1º Fase_ Fit Cultural 2026 - Liga DS (respostas).xlsx`).
As chaves viram os nomes das colunas na planilha do Google Sheets.
"""

from __future__ import annotations

# 10 perguntas de valores da Liga (colunas 9, 10, 11, 13, 14, 15, 16, 18, 19, 20)
# -> somam o "fit de valores" em score.py
PERGUNTAS_VALORES = {
    "valores_1": ("Costumo compartilhar ideias e ouvir as dos outros antes de tomar decisões.", 9),
    "valores_2": ("Me esforço para garantir que todos se sintam à vontade para expressar suas opiniões.", 10),
    "valores_3": ("Gosto de sugerir melhorias em processos ou atividades, mesmo que ainda não existam problemas claros.", 11),
    "valores_4": ("Busco ativamente feedback para melhorar meu desempenho.", 13),
    "valores_5": ("Admito quando cometo erros e busco corrigi-los de forma aberta.", 14),
    "valores_6": ("Quando você trabalha em grupo e percebe que um colega está com dificuldades, o que costuma fazer?", 15),
    "valores_7": ("Como você age ao lidar com pessoas que pensam de forma muito diferente da sua?", 16),
    "valores_8": ("Quando há uma tarefa nova e ninguém se voluntaria, qual costuma ser sua atitude?", 18),
    "valores_9": ("Quando você comete um erro em um projeto, o que faz?", 19),
    "valores_10": ("Se você discorda de uma decisão da diretoria, o que costuma fazer?", 20),
}

# 12 perguntas de afinidade (3 por área), na ordem misturada usada em score.py
# Colunas: RH [32, 37, 39], Projetos [33, 35, 43], RE [31, 34, 38], Training [36, 40, 42]
PERGUNTAS_AFINIDADE = {
    "rh_1": ("Qual seu papel natural em trabalhos coletivos?", 32),
    "projetos_1": ("Se um projeto exige etapas que você não domina, como reage?", 33),
    "re_1": ("Gosta de pensar em formas criativas de contribuir com ideias?", 31),
    "training_1": ("Quando observa um grupo novo trabalhando, o que mais nota?", 36),
    "rh_2": ("Em um grupo com perfis muito diferentes, como você se posiciona?", 37),
    "projetos_2": ("Quando começa algo novo, como organiza suas ideias?", 35),
    "re_2": ("O que mais te motiva ao divulgar algo que faz parte de um grupo?", 34),
    "training_2": ("Se te pedem ajuda em algo que não domina totalmente, o que faz?", 40),
    "rh_3": ("O que você valoriza mais em ambientes colaborativos?", 39),
    "projetos_3": ("O que mais te motiva ao desenvolver um trabalho/tarefa?", 43),
    "re_3": ("Quando há uma ideia nova de campanha, como você reage?", 38),
    "training_3": ("Quando te pedem ajuda em algo que você ainda está aprendendo, o que faz?", 42),
}

# 7 perguntas dissertativas usadas pelo agente de IA (COLUNAS_TEXTO = [6, 7, 8, 27, 28, 29, 30])
PERGUNTAS_DISSERTATIVAS = {
    "diss_1": "Qual o principal motivo para querer fazer parte da Liga Data Science?",
    "diss_2": "Como você acredita que a Liga pode contribuir para o seu desenvolvimento pessoal e profissional?",
    "diss_3": "Que tipo de tarefa ou desafio te deixa mais motivado(a)?",
    "diss_4": "Você prefere atrasar um pouco o prazo de entrega de uma tarefa e entregá-la com mais qualidade ou entregá-la no prazo, mas com a qualidade um pouco comprometida? Justifique",
    "diss_5": "Descreva uma situação em que precisou lidar com prazos apertados. O que fez para equilibrar qualidade e tempo?",
    "diss_6": "Conte uma situação em que um colega não estava contribuindo como o esperado. Como você reagiu?",
    "diss_7": "Qual área da Liga (RH, Projetos, RE ou Training) mais te desperta interesse e por quê?",
}

# 9 perguntas complementares da 1ª Fase do Fit Cultural 2026 (não entram na soma do score.py)
PERGUNTAS_FIT_EXTRAS = {
    "fit_extra_1": ("Como você lida com tarefas que exigem alta concentração e atenção minuciosa a detalhes por longos períodos", 12),
    "fit_extra_2": ("Ao receber múltiplas demandas simultâneas com prazos parecidos, como você organiza sua rotina?", 17),
    "fit_extra_3": ("Você está ocupado com muitas demandas da faculdade e terá uma prova importante em 2 dias, mas um membro do seu departamento pede sua ajuda. O que você faz?", 21),
    "fit_extra_4": ("Imagine que você é diretor de um departamento e um de seus membros não está cumprindo com as demandas. O que você faz?", 22),
    "fit_extra_5": ("Imagine que seu diretor passou para você e outro membro realizarem uma capacitação para a Liga sobre determinado assunto que você ainda não conhece. Como você se planejaria?", 23),
    "fit_extra_6": ("Você está participando de um projeto de programação em que você não conhece muito sobre o tema, mas uma das pessoas de sua equipe sabe bastante do assunto e vem querendo fazer tudo sozinha. O que você faria?", 24),
    "fit_extra_7": ("Suponha que você tenha completado 6 meses de liga na área de RH, no entanto, é anunciado que haverá sabatina no mês seguinte e nenhum dos membros deseja assumir o cargo de diretoria. O que você faria:", 25),
    "fit_extra_8": ("Suponha que você está participando de um programa de estágio ou de uma iniciação científica e esta atividade está tomando muito tempo do seu dia. O que você faria com relação a liga?", 26),
    "fit_extra_9": ("Como lida com diferentes estilos de liderança?", 41),
}

# Escala Likert de concordância observada na planilha de 2026 (cols 9, 10, 11, 13, 14)
OPCOES_CONCORDANCIA = (
    "1 - Discordo totalmente",
    "2 - Discordo parcialmente",
    "3 - Neutro(a)",
    "4 - Concordo parcialmente",
    "5 - Concordo totalmente",
)

# Opções textuais completas de 1 a 5.
OPCOES_RESPOSTA: dict[str, tuple[str, ...] | None] = {
    "valores_1": OPCOES_CONCORDANCIA,
    "valores_2": OPCOES_CONCORDANCIA,
    "valores_3": OPCOES_CONCORDANCIA,
    "valores_4": OPCOES_CONCORDANCIA,
    "valores_5": OPCOES_CONCORDANCIA,
    "valores_6": (
        "1 - Foco apenas nas minhas entregas, pois cada um é responsável pela sua parte",
        "2 - Só ajudo se me pedirem diretamente",
        "3 - Tento ajudar, mas sem comprometer minhas entregas",
        "4 - Procuro entender a situação e oferecer ajuda de forma equilibrada",
        "5 - Me disponho a ajudar ativamente, mesmo que precise reorganizar minhas tarefas",
    ),
    "valores_7": (
        "1 - Evito discutir para não gerar atrito",
        "2 - Escuto por educação, mas prefiro manter minha opinião sem debater",
        "3 - Ouço os argumentos, mas costumo seguir o que já acredito ser melhor",
        "4 - Mostro interesse nas ideias delas e tento achar pelo menos um ponto em comum",
        "5 - Tento compreender o ponto de vista e encontrar aprendizados",
    ),
    "valores_8": (
        "1 - Espero que alguém se ofereça",
        "2 - Fico incomodado(a) com o silêncio do grupo, mas prefiro não me arriscar se não for minha área de conforto",
        "3 - Aceito se me pedirem diretamente",
        "4 - Demonstro interesse em ajudar, desde que alguém me oriente ou divida a responsabilidade comigo",
        "5 - Tomo iniciativa e assumo, se tiver disponibilidade",
    ),
    "valores_9": (
        "1 - Tento corrigir sozinho",
        "2 - Tento consertar sozinho(a) rápido para ver se ninguém percebe; se não der, eu aviso",
        "3 - Corrijo o que consigo e comento apenas se alguém perguntar sobre o problema",
        "4 - Aviso imediatamente quem está diretamente envolvido para resolvermos logo, sem fazer muito alarde",
        "5 - Comunico o erro e ajusto para não repetir",
    ),
    "valores_10": (
        "1 - Guardo para mim",
        "2 - Faço o que foi pedido, mas acabo demonstrando meu descontentamento para as pessoas mais próximas",
        "3 - Reclamo com colegas, mas não falo com a liderança",
        "4 - Faço perguntas à liderança para entender a lógica por trás da decisão, mesmo discordando",
        "5 - Expresso minha opinião de forma respeitosa e construtiva",
    ),
    "rh_1": (
        "1 - Fazer bem a minha parte",
        "2 - Faço minha parte e fico à disposição, mas sem acompanhar muito o andamento do resto do grupo",
        "3 - Cooperar quando necessário",
        "4 - Ajudo na distribuição das demandas e garanto que a minha entrega se conecte bem com a dos outros",
        "5 - Manter o grupo alinhado e motivado",
    ),
    "projetos_1": (
        "1 - Evito assumir essas etapas e prefiro ficar apenas no que já domino",
        "2 - Peço para alguém fazer essa parte para mim enquanto foco estritamente no que já sei",
        "3 - Tento aprender o essencial",
        "4 - Procuro tutoriais rápidos, documentações ou pergunto a colegas para conseguir dar os próximos passos",
        "5 - Busco entender a base para se desenvolver",
    ),
    "re_1": (
        "1 - Prefiro seguir instruções fixas",
        "2 - Gosto de ideias novas, mas prefiro que outras pessoas as estruturem e eu só executo",
        "3 - Contribuo com ideias às vezes",
        "4 - Costumo dar sugestões e ideias frequentes para melhorar processos que eu já conheço",
        "5 - Penso em ideias que possam inovar",
    ),
    "training_1": (
        "1 - Quem comanda",
        "2 - Quem interage mais",
        "3 - O ritmo geral",
        "4 - A divisão das tarefas",
        "5 - Como se organizam",
    ),
    "rh_2": (
        "1 - Fico mais na minha",
        "2 - Foco em quem pensa parecido",
        "3 - Tento adaptar minha forma de falar",
        "4 - Observo como cada um trabalha",
        "5 - Atuo como ponte, alinhando entendimentos",
    ),
    "projetos_2": (
        "1 - Deixo fluir e vejo no caminho",
        "2 - Faço anotações soltas",
        "3 - Faço um esboço mental das etapas principais",
        "4 - Crio uma lista simples de tarefas",
        "5 - Estruturo objetivos, prazos e dependências",
    ),
    "re_2": (
        "1 - Cumprir o cronograma de postagens e entregas",
        "2 - Deixar a comunicação visualmente agradável",
        "3 - Mostrar resultados concretos",
        "4 - Mostrar o impacto prático",
        "5 - Gerar reconhecimento e fortalecer o nome do grupo",
    ),
    "training_2": (
        "1 - Indico alguem experiente",
        "2 - Digo que não sei ajudar nessa parte",
        "3 - Tento ajudar dentro do possível",
        "4 - Dou dicas de onde pesquisar",
        "5 - Pesquiso rapidamente e tento construir a solução junto",
    ),
    "rh_3": (
        "1 - Que cada um cumpra seu papel",
        "2 - Um ambiente leve e sem pressão",
        "3 - Que haja respeito e cordialidade",
        "4 - Comunicação clara para tirar dúvidas",
        "5 - Que exista troca real e apoio mútuo",
    ),
    "projetos_3": (
        "1 - Cumprir o prazo",
        "2 - Fazer algo sem muita dor de cabeça",
        "3 - Ver o resultado",
        "4 - Destravar a próxima etapa do projeto",
        "5 - Observar o planejamento",
    ),
    "re_3": (
        "1 - Prefiro não me envolver e sigo apenas o que já estava planejado",
        "2 - Penso logo no trabalho que vai dar",
        "3 - Aceito se for aprovada por outros",
        "4 - Apoio e sugiro pequenos ajustes",
        "5 - Proponho melhorias e busca alinhar com os objetivos do grupo",
    ),
    "training_3": (
        "1 - Digo que ainda não sei e peço para procurarem outra pessoa",
        "2 - Compartilho apenas os materiais que recebi, sem explicar",
        "3 - Passo o pouco que entendo",
        "4 - Ajudo, mas aviso que estou aprendendo",
        "5 - Tento entender junto e comparar ideias",
    ),
    "fit_extra_1": (
        "2 - Tento focar, mas me distraio com facilidade e acabo quebrando o ritmo",
        "3 - Consigo focar quando necessário, mas preciso fazer várias pausas",
        "4 - Consigo manter um bom nível de foco na maior parte do tempo, com raras pausas estratégicas",
        "5 - Tenho facilidade em manter o foco e gosto de me aprofundar na tarefa",
    ),
    "fit_extra_2": (
        "1 - Começo pela mais fácil e vou resolvendo as outras conforme dá tempo",
        "2 - Anoto o que preciso fazer, mas acabo resolvendo as coisas de forma um pouco aleatória conforme a pressão",
        "3 - Faço uma lista mental simples e tento dividir meu tempo entre elas",
        "4 - Faço uma lista escrita das tarefas e sigo a ordem de chegada ou de cobrança da equipe",
        "5 - Estruturo um cronograma claro, priorizando pelo nível de impacto e urgência de cada entrega",
    ),
    "fit_extra_3": None,
    "fit_extra_4": None,
    "fit_extra_5": None,
    "fit_extra_6": None,
    "fit_extra_7": None,
    "fit_extra_8": None,
    "fit_extra_9": (
        "1 - Prefiro seguir o que pedem",
        "3 - Me adapto ao necessário",
        "4 - Mapeio o que esperam de mim",
        "5 - Analiso como agir melhor sob cada perfil",
    ),
    "diss_1": None,
    "diss_2": None,
    "diss_3": None,
    "diss_4": None,
    "diss_5": None,
    "diss_6": None,
    "diss_7": None,
}


def montar_respostas_score(respostas: dict) -> dict[int, object]:
    """Converte {chave_da_pergunta: nota} em {coluna_do_score: nota}.

    É o formato que `score.calcular_score` espera. Chave ausente vira None (nota 0).
    """
    todas = {**PERGUNTAS_VALORES, **PERGUNTAS_AFINIDADE}
    return {coluna: respostas.get(chave) for chave, (_, coluna) in todas.items()}


CABECALHO_PLANILHA = (
    ["data_inscricao", "nome", "email", "curso", "ano_inicio"]
    + list(PERGUNTAS_VALORES)
    + list(PERGUNTAS_AFINIDADE)
    + list(PERGUNTAS_FIT_EXTRAS)
    + list(PERGUNTAS_DISSERTATIVAS)
    + [
        "Pontos_RH", "Pontos_Projetos", "Pontos_Training", "Pontos_RE",
        "Area_Sugerida", "Penalizacoes", "Fit_Valores", "Fit_Pontos",
    ]
)
