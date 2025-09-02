Organizador de Arquivos por Categoria

Este script em Python organiza automaticamente arquivos em uma massa, movendo-os para subpastas de acordo com sua extensão (imagens, documentos, músicas, vídeos, etc).

📂 Funcionalidade

Cria automaticamente subpastas para cada categoria definida.

Mova arquivos para a subpasta correspondente de acordo com a extensão.

Ignora diretores já existentes.

Função em Linux (e também em Windows, com algoritmos adaptações).

🚀 Como usar

Clonar ou copiar o código para um arquivo Python, por exemplo:

organizador.py


Instalar o Python (se ainda não tiver):

atualização sudo apt
sudo apt instalar python3


Editar o caminho da massa de origem:
No código, altere a linha:

pasta_origem = "/home/seu_usuario/Downloads"


Substitua seu_usuario pelo seu nome de usuário (ou use os.path.expanduser("~/Downloads") para detectar automaticamente).

Executar o script:

python3 organizador.py


Os arquivos são movidos automaticamente para as massas correspondentes dentro da massa definida.

📑 Categorias padrão

Imagens → .png, .jpg, .gif

Documentos → .pdf, .xml

Vídeos → .mp4, .avi

Músicas → .mp3, .wav

Arquivos compactos → .zip, .rar

Você pode editar o dicionário categorias no código para adicionar mais extensões.

🔧 Exemplo de saúde

Se você tiver um arquivo foto.jpg em sua massa Downloads, ele será movido para:

Downloads/Imagens/foto.jpg


E assim por diante para os demais tipos de arquivo.
