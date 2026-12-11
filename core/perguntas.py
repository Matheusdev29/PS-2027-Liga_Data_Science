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
# Colunas: RH [32, 37, 39], Projetos [33, 35, 43], Relações Exteriores [31, 34, 38], Training [36, 40, 42]
PERGUNTAS_AFINIDADE = {
    "rh_1": ("Qual seu papel natural em trabalhos coletivos?", 32),
    "projetos_1": ("Se um projeto exige etapas que você não domina, como reage?", 33),
    "relacoes_exteriores_1": ("Gosta de pensar em formas criativas de contribuir com ideias?", 31),
    "training_1": ("Quando observa um grupo novo trabalhando, o que mais nota?", 36),
    "rh_2": ("Em um grupo com perfis muito diferentes, como você se posiciona?", 37),
    "projetos_2": ("Quando começa algo novo, como organiza suas ideias?", 35),
    "relacoes_exteriores_2": ("O que mais te motiva ao divulgar algo que faz parte de um grupo?", 34),
    "training_2": ("Se te pedem ajuda em algo que não domina totalmente, o que faz?", 40),
    "rh_3": ("O que você valoriza mais em ambientes colaborativos?", 39),
    "projetos_3": ("O que mais te motiva ao desenvolver um trabalho/tarefa?", 43),
    "relacoes_exteriores_3": ("Quando há uma ideia nova de campanha, como você reage?", 38),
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
    "diss_7": "Qual área da Liga (RH, Projetos, Relações Exteriores ou Training) mais te desperta interesse e por quê?",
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

# Opções textuais registradas na planilha de 2026.
# `None` indica pergunta dissertativa ou questão situacional cujas alternativas
# completas não constam na planilha de respostas (usar texto aberto ou escala 1-5).
OPCOES_RESPOSTA: dict[str, tuple[str, ...] | None] = {
    "valores_1": OPCOES_CONCORDANCIA,
    "valores_2": OPCOES_CONCORDANCIA,
    "valores_3": OPCOES_CONCORDANCIA,
    "valores_4": OPCOES_CONCORDANCIA,
    "valores_5": OPCOES_CONCORDANCIA,
    "valores_6": (
        "2 - Só ajudo se me pedirem diretamente",
        "3 - Tento ajudar, mas sem comprometer minhas entregas",
        "4 -
