import sys  
from rich import print
from time import sleep

def printLyrics():
    lines = [
        ("I thought my heart had felt it all",0.08),
        ("I swam for miles across the ocean, never met the shore",0.08),
        ("My eyes were closed, my highs were lows",0.08),
        ("Just gettin' drunk on pills and potions, cravin' something more",0.08),
        ("Traveled the world, but it got me nowhere Nothing could ever compare",0.08),
        ("A kiss, a touch, a song that made me cry And all the drugs I've done, they never got me higher",0.08),
        ("Than the first time we met There's nothing like the first time we met",0.08),
        ("I crashed my car, oh, baby, I was flyin' And I talk to God, He couldn't get me higher",0.08),
        ("Than the first time we met There's nothing like the first time, the first time we met",0.10),
        ("That night, the stars aligned Heaven dropped a line",0.08),
        ("Before you, I was just a flare in the sky A kid too afraid to go to play in the light",0.08),
        ("A colorless painter, a man with no sight",0.06),
        ("Before you, I was nothing, was nothing, had nothing I only had",0.08),
        ("A kiss, a touch, a song that made me cry And all the drugs I've done, they never got me higher",0.09),
        ("Than the first time we met There's nothing like the first time we met",0.08),
        ("I crashed my car, oh, baby, I was flyin' And I talk to God, He couldn't get me higher",0.08),
        ("Than the first time we met There's nothing like the first time, the first time we met",0.10),
        ("You set the room on fire",0.04),
        ("You take the angels higher",0.06),
        ("I heard a thousand choirs",0.04),
        ("Oh, baby, you ain't seen nothing yet",0.04),
        ("Traveled the world, it got me nowhere",0.05),
        ("Nothing could ever compare",0.03),
        ("A kiss, a touch, a song that made me cry And all the drugs I've done, they never got me higher",0.09),
        ("Than the first time we met There's nothing like the first time we met",0.08),
        ("And when i crashed my car, oh, baby, I was flyin' And I talk to God, He couldn't get me higher",0.07),
        ("Than the first time we met There's nothing like the first time, the first time we met",0.10),
        ("The first time we met",0.03),
        ("The first time we met",0.05),
        ("There's nothing like the first time, the first time we met",0.06),       
    ]
    
    delays = [0.2, 1, 0.2, 1, 0.2, 0.8, 0.2, 0.5, 0.18, 0.1, 0.15, 0.3, 0.3, 0.1, 0.5, 
              0.2, 0.3, 0.2, 0.1, 0.2, 0.15, 0.2, 0.2, 0.5, 0.18, 0.3, 0.2, 0.2, 0.1, 0.5]

    for i, (line, char_delay) in enumerate(lines):
        for char in line:
            print(f"[bold][gold3]{char}[/bold][/gold3]", end='')
            sys.stdout.flush()
            sleep(char_delay)
        print()
        sleep(delays[i])

    # Mostrar coração e mensagem
    heart = [
        "   -----       -----   ",
        "  -------     -------  ",
        " ---------   --------- ",
        " ---------- ---------- ",
        " --------------------- ",
        "  -------------------  ",
        "   -----------------   ",
        "    ---------------    ",
        "     -------------     ",
        "      -----------      ",
        "       ---------       ",
        "        -------        ",
        "         -----         ",
        "          ---          ",
        "           -           "
    ]

    print()
    for row in heart:
        print(f"[red]{row}[/red]")
    print("[bold magenta]Vitoria Lopes de Albuquerque, eu dedico essa música a ti, você é a mulher que eu escolhi para minha vida e que iria escolher até mesmo em outras vidas. Quero que saiba que eu te amo muito, sei que pode parecer que não ou que nosso amor é muito recente pra ser tudo isso que eu sinto,"
        "porém você despertou algo em mim que eu nunca senti antes, contigo eu tenho vontade de viver, de correr, de sorrir, de estar cada momento, cada segundo, cada milésimo de segundo ao seu lado. Se fosse pra te descrever com apenas uma frase, eu diria que seria a frase mais longa escrita em todos os tempos."
        "Você tem um brilho único, um olhar único, um sorriso único onde tudo se encaixa de uma forma tão perfeita que quando eu te olho, faz meu coração acelerar cada vez mais, cada vez que eu te beijo é como se eu estivesse tendo um pico de adrenalina enorme, quando eu te abraço, meu coração fica quente e agitado,"
        "quando você me olha nos olhos, é como se eu estivesse olhando diretamente ao brilho do espírito santo, seus olhos são como fogo que arde e acende meu coração. Cara, eu posso ficar facilmente escrvendo a noite toda pra vc mas nada disso aqui se compara ao que quero viver contigo, quero te tonar a mulher mais feliz do mundo," 
       "te trazer conforto, segurança, amor, carinho e acima de tudo, quero fazer você se sentir como você realmente merece ser tratada, Deus não me deu a oportunidade e a benção de namorar contigo, somente para que tenhamos um momento de felicidade, ao teu lado eu quero ter diversos momentos de felicidade, onde eu irei te consquitar dia após dia."
        "Se pareci muito emocionado ou muito grudento escrevendo isso e te assustei, peço perdão, eu só queria escrever esse pequeno texto para vc meu bem, para que possa ficar quardado na sua memória o quaõ importante você é e sempre será pra mim. te amo <3[/bold magenta] ❤")

# Executar
printLyrics()