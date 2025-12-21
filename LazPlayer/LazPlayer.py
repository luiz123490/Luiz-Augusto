import pygame
import os
import sys
import random
import shutil
import threading

pygame.mixer.init()
pygame.init()
pygame.display.set_mode((1, 1))
pasta = os.path.dirname(os.path.abspath(__file__))
playlist_atual = None
indice_atual = 0
lista_final = []
avanco_auto = True
MUSIC_END = pygame.USEREVENT + 1
pygame.mixer.music.set_endevent(MUSIC_END)
def mostrar_menu():
    print("--opções--")
    print("---p = pausar---")
    print("---p2 = parar---")
    print("---c = continuar---")
    print("---t = trocar de musica---")
    print("---s = sair do programa---")
    print("escolha: ", end="", flush=True)
def tocar(indice):
        global indice_atual, avanco_auto, lista_final
        indice_atual = indice
        avanco_auto = True
        pygame.mixer.music.load(lista_final[indice])
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play()
        print(f"\ntocando {indice+1} - {os.path.basename(lista_final[indice])}", flush=True)
        mostrar_menu()
def menu_comandos():
    global indice_atual, avanco_auto, lista_final
    while True:
        comando = input().strip()
        if comando == "p":
            pygame.mixer.music.pause()
            mostrar_menu()
        elif comando == "p2":
            pygame.mixer.music.stop()
            avanco_auto = False
            print("musica parada.", flush=True)
            try:
                for i, musica in enumerate(lista_final, start=1):
                    print(f"{i} - {os.path.basename(musica)}")
                nova0 = int(input("digite a próxima música: ")) - 1
                if 0<= nova0 < len(lista_final):
                    indice_atual = nova0
                    tocar(indice_atual)
            except ValueError:
                print("entrada inválida", flush=True)       
        elif comando == "c":
            pygame.mixer.music.unpause()
            mostrar_menu()
        elif comando == "t":
            for i, musica in enumerate(lista_final, start=1):
                print(f"{i} - {os.path.basename(musica)}", flush=True)
            try:
                avanco_auto = False
                nova = int(input("digite o número da música: ")) - 1
                if 0 < nova <len(lista_final):
                    tocar(nova)
            except ValueError:
                print("entrada inválida.", flush=True)
        elif comando == "s":
            pygame.mixer.music.stop()
            avanco_auto = False
            sys.exit()
            return
        else:
            print("comando inválido", flush=True)
pasta_playlist = os.path.join(pasta, "playlists")
if not os.path.exists(pasta_playlist):
    os.mkdir(pasta_playlist)
musicas = []
for diretorio, subpastas, arquivos in os.walk(pasta):
    for arq in arquivos:
        if arq.endswith(".mp3"):
             caminho = os.path.join(diretorio, arq)
             musicas.append(caminho)
print("--OPÇÕES PRINCIPAIS--")
print("--1= entrar na pasta principal--")
print("--2= gerenciar playlists--")
opcao_principal = int(input("escolha: "))
if opcao_principal == 1:
    musicas = []
    for diretorio, subpastas, arquivos in os.walk(pasta):
        if diretorio.startswith(pasta_playlist):
            continue
        for arq in arquivos:
            if arq.endswith(".mp3"):
                caminho = os.path.join(diretorio, arq)
                musicas.append(caminho)
    print("escolha o modo de músicas.")
    print("1-ordenada")
    print("2-aleatória.")
    print("lista e musicas:")
    modo = int(input("digite 1 para ordenada ou 2 para aleatória: "))
    if modo == 1:
        lista_final = musicas[:]
        print("lista de músicas ordenadas: ")
        for i, musica in enumerate(lista_final, start=1):
            print(f"{i} - {os.path.basename(musica)}")
        escolha = int(input("digite o número da música para tocar: "))
        if 1<= escolha <=len(lista_final):
            indice_atual = escolha - 1
            tocar(indice_atual)
    elif modo == 2:
        lista_final = musicas[:]
        random.shuffle(lista_final)
        print("lista de músicas aleatórias: ")
        for i, musica in enumerate(lista_final, start=1):
            print(f"{i} - {os.path.basename(musica)}")
        escolha = int(input("digite o número da música para tocar: "))
        if 1<= escolha <=len(lista_final):
            indice_atual = escolha - 1
            tocar(indice_atual)
elif opcao_principal == 2:
    playlists = os.listdir(pasta_playlist)
    print("\nPlaylists disponíveis: ")
    for i, pl in enumerate(playlists, start=1):
        print(f"{i} - {pl}")
    print("--opções de playlists--")
    print("--1 = criar uma playlist--")
    print("--2 = entrar numa playlist--")
    print("--3 = remover uma playlist--")
    subopcao = int(input("digite as opções: "))
    if subopcao == 1:
        nome_novo = input("digite o nome da nova playlist: ")
        playlist_atual = os.path.join(pasta_playlist, nome_novo)
        if not os.path.exists(playlist_atual):
            os.mkdir(playlist_atual)
            print(f"playlist {nome_novo} criada com sucesso.")
            sys.exit
        else:
            print("essa playlist já existe.")
    elif subopcao == 2:
        escolha_pl = int(input("digite o número da playlist para entrar: ")) - 1
        if 0<= escolha_pl <len(playlists):
            playlist_atual = os.path.join(pasta_playlist, playlists[escolha_pl])
            print(f"entro na playlist '{playlists[escolha_pl]}'")
        print("--opções playlists--")
        print("--1= adicionar música á playlist--")
        print("--2 = remover música da playlist--")
        print("--3 = tocar música da playlist--")

        opcao = int(input("digite as opções: "))
        if opcao == 1:
            if playlist_atual is None:
                print("nenhuma playlist foi encontrada.")
            else:
                print("\nMúsica para a pasta principal")
                musicas_principal = []
                for diretorio, subpastas, arquivos in os.walk(pasta):
                    if diretorio.startswith(pasta_playlist):
                        continue
                    for arq in arquivos:
                        if arq.endswith(".mp3"):
                            caminho = os.path.join(diretorio, arq)
                            musicas_principal.append(caminho)
                for i, musica in enumerate(musicas_principal, start=1):
                    print(f"{i} {os.path.basename(musica)}")
                add = int(input("digite o  numero da música para adicionar: ")) - 1
                if 0 <=add < len(musicas_principal):
                    destino = os.path.join(playlist_atual, os.path.basename(musicas_principal[add]))
                    if os.path.exists(destino):
                            print("essa música já foi adicionada antes.")
                    else:
                        shutil.copy(musicas_principal[add], destino)
                        print(f"adicionada {os.path.basename(musicas_principal[add])}")
                        
        elif opcao == 2:
            if playlist_atual is None:
                print("nenhuma playlist selecionada.")
            else:
                arquivos = os.listdir(playlist_atual)
                for i, musica in enumerate(arquivos, start=1):
                    print(f"{i} - {musica}")
                rem = int(input("digite o número da música pra remover: ")) - 1
                if 0 <= rem < len(arquivos):
                    arquivos = os.listdir(playlist_atual)
                    caminho = os.path.join(playlist_atual, arquivos[rem])
                    os.remove(caminho)
                    print(f"removida = {arquivos[rem]}")
                    sys.exit()
                else:
                    print("número inválido;.")
        elif opcao == 3:
            if playlist_atual is None:
                print("nenhuma playlist foi selecionada.")
            else:
                print("escolha o modo de músicas.")
                print("1-ordenada")
                print("2-aleatória.")
                print("lista e musicas:")
                modo = int(input("digite 1 para ordenada ou 2 para aleatória: "))
                [os.path.join(playlist_atual, f) for f in os.listdir(playlist_atual) if f.endswith(".mp3")]
                if modo == 1:
                    arquivos = [os.path.join(playlist_atual, f) for f in os.listdir(playlist_atual) if f.endswith(".mp3")]
                    lista_final = arquivos[:]
                    print("lista de músicas ordenadas: ")
                    for i, musica in enumerate(lista_final, start=1):
                        print(f"{i} - {os.path.basename(musica)}")
                    escolha = int(input("digite o número da música para tocar:"))
                    if 1<= escolha <=len(lista_final):
                        indice_atual = escolha - 1
                        tocar(indice_atual)
                        mostrar_menu()
                elif modo == 2:
                    arquivos = [os.path.join(playlist_atual, f) for f in os.listdir(playlist_atual) if f.endswith(".mp3")]
                    lista_final = arquivos[:]
                    print("lista de músicas aleatórias: ")
                    random.shuffle(lista_final)
                    for i, musica in enumerate(lista_final, start=1):
                        print(f"{i} - {os.path.basename(musica)}")
                    escolha = int(input("digite o número da música para tocar: "))
                    if 1<= escolha <=len(lista_final):
                        indice_atual = escolha - 1
                        tocar(indice_atual)
                        mostrar_menu()

    elif subopcao == 3:
        playlists = os.listdir(pasta_playlist)
        if not playlists:
            print("playlist não encontrada.")
        else:
            print("\nPlaylists disponíveis: ")
            for i, pl in enumerate(playlists, start=1):
                print(f"{i} - {pl}")
            rem_pl = int(input("digite o número da playlist para remover: ")) -1
            if 0<= rem_pl <len(playlists):
                playlist_remover = os.path.join(pasta_playlist, playlists[rem_pl])
                shutil.rmtree(playlist_remover)
                print(f"playlist '{playlists[rem_pl]}' removida.")
                if playlist_atual == playlist_remover:
                    playlist_atual = None
                    sys.exit()
            else:
                print("número inválido.")
threading.Thread(target=menu_comandos, daemon=True).start()
while True:
    pygame.event.pump()
    for event in pygame.event.get():
        if event.type == MUSIC_END and avanco_auto:
            prox = indice_atual + 1
            if prox <len(lista_final):
                tocar(prox)
            else:
                print("reiniciando a playlist...", flush=True)
                indice_atual = 0
                tocar(indice_atual)
    pygame.time.wait(50)