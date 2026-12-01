meme_dict = {
    "CRINGE": "Algo vergonhoso, bizarro ou constrangedor.",
    "STALKEAR": "Investigar a vida ou o perfil de alguém nas redes sociais.",
    "TROLAR": "Fazer uma pegadinha, zombar ou pregar uma peça em alguém.",
    "TANKAR": "Aguentar, suportar ou segurar o riso diante de uma situação.",
    "HYPE": "Grande expectativa ou empolgação em torno de algo novo.",
    "FLOPAR": "Fracassar, não ter o sucesso esperado (comum para posts ou lançamentos).",
    "RED FLAG": "Sinal de alerta ou aviso de que algo ou alguém pode ser tóxico/problemático.",
    "BASEADO": "Opinião autêntica e corajosa, que não se importa com a aprovação alheia (do inglês 'based').",
    "SKIBIDI": "Termo de humor absurdo da internet/Geração Alfa, usado como meme ou adjetivo sem sentido fixo.",
    "RIZZ": "Charme, habilidade natural de paquerar ou encantar alguém (abreviação de 'charisma').",
    "NPC": "Pessoa sem personalidade própria, que parece agir no automático como um personagem de jogo.",
    "FLEX": "Exibir conquistas, roupas caras ou bens para impressionar os outros.",
    "SHITPOST": "Postagem ou meme de qualidade propositalmente duvidosa e humor sem sentido.",
    "GASLIGHTING": "Manipulação psicológica que faz a pessoa duvidar da própria sanidade ou memória."
}
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('não encontrei ta')
