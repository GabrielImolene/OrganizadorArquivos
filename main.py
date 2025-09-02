import os
import shutil


pasta_origem = "/home/gabriel/Downloads"

categorias = {
    'Imagens': ['.png', '.jpg', '.gif'],
    'Documentos': ['.pdf', '.xml','.docx', '.txt','.xlsx'],
    'Videos': ['.mp4', '.avi'],
    'Musicas': ['.mp3', '.wav'],
    'Arquivos compactados': ['.zip', '.rar']
}

# Criar pastas das categorias
for categoria in categorias:
    caminho_destino = os.path.join(pasta_origem, categoria)
    os.makedirs(caminho_destino, exist_ok=True)

# Verificar arquivos na pasta
for arquivo in os.listdir(pasta_origem):
    caminho_arquivo = os.path.join(pasta_origem, arquivo)

    # Ignorar diretórios/pastas
    if os.path.isdir(caminho_arquivo):
        continue

    _, extensao = os.path.splitext(arquivo)

    for categoria, extensoes in categorias.items():
        if extensao.lower() in extensoes:
            caminho_destino = os.path.join(pasta_origem, categoria)
            shutil.move(caminho_arquivo, caminho_destino)
            print(f"Movido: {arquivo} para {categoria}")
            break
