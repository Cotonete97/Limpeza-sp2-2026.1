# ============================================================
# VERSÃO COMENTADA PARA ESTUDO - SP2
# Arquivo original: src/data/preprocess.py
# Papel no projeto: Tarefa 02: sua parte; limpa/sanitiza texto bruto, remove quebras de linha, acentos, pontuação e organiza CSV higienizado.
# Observação: a lógica do código foi preservada; foram adicionados apenas comentários didáticos.
# ============================================================

#Manos, para funcionar precisa dar um "python -m pip install --upgrade pip setuptools wheel", um "python -m pip install spacy" e um "python -m spacy download pt_core_news_sm"
# Se não der esses pip install que citei, até funciona. Mas a retirada das preposições fica mais imprecisa

# ESTUDO L4: Ativa compatibilidade futura de anotações de tipo, evitando alguns problemas com tipos escritos como texto.
from __future__ import annotations
# ESTUDO L5: Importa Path para montar caminhos de arquivos/pastas de forma mais organizada.
from pathlib import Path
# ESTUDO L6: Importa a biblioteca csv para escrever/ler arquivos separados por colunas.
import csv
# ESTUDO L7: Importa re para usar expressões regulares na limpeza/correção de texto.
import re
# ESTUDO L8: Importa unicodedata para normalizar caracteres e remover acentos.
import unicodedata

# ESTUDO L10: Inicia um bloco de tentativa: o código abaixo pode falhar e será tratado no except.
try:
    # ESTUDO L11: Importa o spaCy para processamento de linguagem natural em português.
    import spacy
# ESTUDO L12: Trata o caso em que uma biblioteca opcional não está instalada.
except ImportError:
    # ESTUDO L13: Calcula/define o valor de spacy para ser usado nas próximas etapas.
    spacy = None  

# ESTUDO L15: Monta um caminho absoluto com base na localização deste arquivo no projeto.
BASE_DIR = Path(__file__).resolve().parents[2]
# ESTUDO L16: Define a pasta base do projeto para montar caminhos de entrada e saída.
CAMINHO_ENTRADA = BASE_DIR / "data" / "raw" / "raw.txt"
# ESTUDO L17: Define um caminho usado pelo script para encontrar ou salvar arquivos do projeto.
CAMINHO_SAIDA = (
    # ESTUDO L18: Executa esta instrução do projeto: BASE_DIR / 'data' / 'dados_processados' / 'chamados_higienizados.csv'.
    BASE_DIR / "data" / "dados_processados" / "chamados_higienizados.csv"
# ESTUDO L19: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
)

# ESTUDO L21: Define a função carregar_modelo_spacy, que será chamada em outra parte do projeto.
def carregar_modelo_spacy() -> "spacy.Language | None":
    # ESTUDO L22: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
    if spacy is None:
        # ESTUDO L23: Devolve o resultado desta função para quem chamou a função.
        return None
    # ESTUDO L24: Inicia um laço for para percorrer uma sequência de itens.
    for nome_modelo in ["pt_core_news_sm", "pt_core_news_md", "pt_core_news_lg", "pt"]:
        # ESTUDO L25: Inicia um bloco de tentativa: o código abaixo pode falhar e será tratado no except.
        try:
            # ESTUDO L26: Devolve o resultado desta função para quem chamou a função.
            return spacy.load(nome_modelo) 
        # ESTUDO L27: Captura qualquer erro inesperado nesse trecho.
        except Exception:
            # ESTUDO L28: Pula o restante desta repetição e passa para o próximo item do laço.
            continue
    # ESTUDO L29: Devolve o resultado desta função para quem chamou a função.
    return None

# ESTUDO L31: Calcula/define o valor de NLP_PORTUGUES para ser usado nas próximas etapas.
NLP_PORTUGUES = carregar_modelo_spacy()
# ESTUDO L32: Calcula/define o valor de PREPOSICOES_FALLBACK para ser usado nas próximas etapas.
PREPOSICOES_FALLBACK = {
    # ESTUDO L33: Executa esta instrução do projeto: 'ante',.
    "ante",
    # ESTUDO L34: Executa esta instrução do projeto: 'apos',.
    "apos",
    # ESTUDO L35: Executa esta instrução do projeto: 'após',.
    "após",
    # ESTUDO L36: Executa esta instrução do projeto: 'ate',.
    "ate",
    # ESTUDO L37: Executa esta instrução do projeto: 'até',.
    "até",
    # ESTUDO L38: Executa esta instrução do projeto: 'com',.
    "com",
    # ESTUDO L39: Executa esta instrução do projeto: 'contra',.
    "contra",
    # ESTUDO L40: Executa esta instrução do projeto: 'de',.
    "de",
    # ESTUDO L41: Executa esta instrução do projeto: 'desde',.
    "desde",
    # ESTUDO L42: Executa esta instrução do projeto: 'em',.
    "em",
    # ESTUDO L43: Executa esta instrução do projeto: 'entre',.
    "entre",
    # ESTUDO L44: Executa esta instrução do projeto: 'para',.
    "para",
    # ESTUDO L45: Executa esta instrução do projeto: 'perante',.
    "perante",
    # ESTUDO L46: Executa esta instrução do projeto: 'por',.
    "por",
    # ESTUDO L47: Executa esta instrução do projeto: 'sem',.
    "sem",
    # ESTUDO L48: Executa esta instrução do projeto: 'sob',.
    "sob",
    # ESTUDO L49: Executa esta instrução do projeto: 'sobre',.
    "sobre",
    # ESTUDO L50: Executa esta instrução do projeto: 'tras',.
    "tras",
    # ESTUDO L51: Executa esta instrução do projeto: 'trás',.
    "trás",
# ESTUDO L52: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
}

# ESTUDO L54: Define a função limpar_texto_bruto, que será chamada em outra parte do projeto.
def limpar_texto_bruto(texto_bruto: str) -> str:
    # ESTUDO L55: Executa esta instrução do projeto: '''.
    """
    Aplica sanitização básica ao texto após a remoção de preposições.

    Transforma o texto em minúsculo, remove quebras de linha, retira
    acentos, pontuação e caracteres especiais e normaliza espaços.
    """
    # ESTUDO L61: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
    if texto_bruto is None:
        # ESTUDO L62: Devolve o resultado desta função para quem chamou a função.
        return ""

    # ESTUDO L64: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = texto_bruto.lower()
    # ESTUDO L65: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = texto_limpo.replace("\n", " ").replace("\r", " ")
    # ESTUDO L66: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = unicodedata.normalize("NFD", texto_limpo)
    # ESTUDO L67: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = "".join(
        # ESTUDO L68: Calcula/define o valor de c for c in texto_limpo if unicodedata.category(c) ! para ser usado nas próximas etapas.
        c for c in texto_limpo if unicodedata.category(c) != "Mn"
    # ESTUDO L69: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
    )
    # ESTUDO L70: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = re.sub(r"[^\w\s]", " ", texto_limpo)
    # ESTUDO L71: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = texto_limpo.replace("_", " ")
    # ESTUDO L72: Calcula/define o valor de texto_limpo para ser usado nas próximas etapas.
    texto_limpo = re.sub(r"\s+", " ", texto_limpo).strip()

    # ESTUDO L74: Devolve o resultado desta função para quem chamou a função.
    return texto_limpo

# ESTUDO L76: Define a função remover_preposicoes, que será chamada em outra parte do projeto.
def remover_preposicoes(texto_original: str) -> str:
    # ESTUDO L77: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
    if NLP_PORTUGUES is not None:
        # ESTUDO L78: Calcula/define o valor de doc para ser usado nas próximas etapas.
        doc = NLP_PORTUGUES(texto_original)
        # ESTUDO L79: Calcula/define o valor de tokens para ser usado nas próximas etapas.
        tokens = [token.text for token in doc if token.pos_ != "ADP"]
        # ESTUDO L80: Devolve o resultado desta função para quem chamou a função.
        return " ".join(tokens)

    # ESTUDO L82: Calcula/define o valor de tokens_originais para ser usado nas próximas etapas.
    tokens_originais = texto_original.split()
    # ESTUDO L83: Calcula/define o valor de tokens_filtrados para ser usado nas próximas etapas.
    tokens_filtrados = [
        # ESTUDO L84: Executa esta instrução do projeto: token.
        token
        # ESTUDO L85: Inicia um laço for para percorrer uma sequência de itens.
        for token in tokens_originais
        # ESTUDO L86: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
        if token.lower() not in PREPOSICOES_FALLBACK
    # ESTUDO L87: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
    ]
    # ESTUDO L88: Devolve o resultado desta função para quem chamou a função.
    return " ".join(tokens_filtrados)

# ESTUDO L90: Define a função higienizar_arquivo, que será chamada em outra parte do projeto.
def higienizar_arquivo(
    # ESTUDO L91: Define um caminho usado pelo script para encontrar ou salvar arquivos do projeto.
    caminho_entrada: Path = CAMINHO_ENTRADA,
    # ESTUDO L92: Define um caminho usado pelo script para encontrar ou salvar arquivos do projeto.
    caminho_saida: Path = CAMINHO_SAIDA,
# ESTUDO L93: Executa esta instrução do projeto: ) -> None:.
) -> None:
    # ESTUDO L94: Executa esta instrução do projeto: '''.
    """
    Lê o arquivo de entrada e gera um CSV higienizado com remoção de
    preposições. As colunas de saída são:
    id, titulo_higienizado, descricao_higienizada, texto_final_higienizado,
    categoria, prioridade.
    """
    # ESTUDO L100: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
    if not caminho_entrada.exists():
        # ESTUDO L101: Interrompe a execução lançando um erro explícito com mensagem explicativa.
        raise FileNotFoundError(
            # ESTUDO L102: Executa esta instrução do projeto: f'Arquivo de entrada não encontrado: {caminho_entrada}'.
            f"Arquivo de entrada não encontrado: {caminho_entrada}"
        # ESTUDO L103: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
        )

    # ESTUDO L105: Cria a pasta de destino se ela ainda não existir.
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)

    # ESTUDO L107: Calcula/define o valor de total_linhas para ser usado nas próximas etapas.
    total_linhas = 0
    # ESTUDO L108: Calcula/define o valor de total_validas para ser usado nas próximas etapas.
    total_validas = 0
    # ESTUDO L109: Calcula/define o valor de total_invalidas para ser usado nas próximas etapas.
    total_invalidas = 0

    # ESTUDO L111: Calcula/define o valor de with caminho_entrada.open("r", encoding para ser usado nas próximas etapas.
    with caminho_entrada.open("r", encoding="utf-8", newline="") as arquivo_in, \
         caminho_saida.open("w", encoding="utf-8", newline="") as arquivo_out:

        # ESTUDO L114: Calcula/define o valor de escritor para ser usado nas próximas etapas.
        escritor = csv.DictWriter(
            # ESTUDO L115: Executa esta instrução do projeto: arquivo_out,.
            arquivo_out,
            # ESTUDO L116: Calcula/define o valor de fieldnames para ser usado nas próximas etapas.
            fieldnames=[
                # ESTUDO L117: Executa esta instrução do projeto: 'id',.
                "id",
                # ESTUDO L118: Executa esta instrução do projeto: 'titulo_higienizado',.
                "titulo_higienizado",
                # ESTUDO L119: Executa esta instrução do projeto: 'descricao_higienizada',.
                "descricao_higienizada",
                # ESTUDO L120: Executa esta instrução do projeto: 'texto_final_higienizado',.
                "texto_final_higienizado",
                # ESTUDO L121: Executa esta instrução do projeto: 'categoria',.
                "categoria",
                # ESTUDO L122: Executa esta instrução do projeto: 'prioridade',.
                "prioridade",
            # ESTUDO L123: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
            ],
        # ESTUDO L124: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
        )
        # ESTUDO L125: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
        escritor.writeheader()

        # ESTUDO L127: Inicia um laço for para percorrer uma sequência de itens.
        for numero_linha, linha in enumerate(arquivo_in, start=1):
            # ESTUDO L128: Calcula/define o valor de total_linhas + para ser usado nas próximas etapas.
            total_linhas += 1
            # ESTUDO L129: Calcula/define o valor de linha para ser usado nas próximas etapas.
            linha = linha.strip()

            # ESTUDO L131: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
            if not linha:
                # ESTUDO L132: Pula o restante desta repetição e passa para o próximo item do laço.
                continue

            # ESTUDO L134: Calcula/define o valor de partes para ser usado nas próximas etapas.
            partes = linha.split("|")
            # ESTUDO L135: Verifica uma condição; o bloco abaixo só executa se essa condição for verdadeira.
            if len(partes) != 5:
                # ESTUDO L136: Calcula/define o valor de total_invalidas + para ser usado nas próximas etapas.
                total_invalidas += 1
                # ESTUDO L137: Exibe uma mensagem no terminal para orientar quem está executando o projeto.
                print(
                    # ESTUDO L138: Executa esta instrução do projeto: f'[AVISO] Linha {numero_linha} ignorada: '.
                    f"[AVISO] Linha {numero_linha} ignorada: "
                    # ESTUDO L139: Executa esta instrução do projeto: f'esperava 5 campos, mas vieram {len(partes)}.'.
                    f"esperava 5 campos, mas vieram {len(partes)}."
                # ESTUDO L140: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
                )
                # ESTUDO L141: Pula o restante desta repetição e passa para o próximo item do laço.
                continue

            # ESTUDO L143: Calcula/define o valor de id_chamado, titulo, descricao, categoria, prioridade para ser usado nas próximas etapas.
            id_chamado, titulo, descricao, categoria, prioridade = partes

            # ESTUDO L145: Calcula/define o valor de titulo_sem_preposicoes para ser usado nas próximas etapas.
            titulo_sem_preposicoes = remover_preposicoes(titulo)
            # ESTUDO L146: Calcula/define o valor de descricao_sem_preposicoes para ser usado nas próximas etapas.
            descricao_sem_preposicoes = remover_preposicoes(descricao)

            # ESTUDO L148: Calcula/define o valor de titulo_higienizado para ser usado nas próximas etapas.
            titulo_higienizado = limpar_texto_bruto(titulo_sem_preposicoes)
            # ESTUDO L149: Calcula/define o valor de descricao_higienizada para ser usado nas próximas etapas.
            descricao_higienizada = limpar_texto_bruto(descricao_sem_preposicoes)

            # ESTUDO L151: Calcula/define o valor de texto_final_higienizado para ser usado nas próximas etapas.
            texto_final_higienizado = (
                # ESTUDO L152: Executa esta instrução do projeto: f'{titulo_higienizado} {descricao_higienizada}'.
                f"{titulo_higienizado} {descricao_higienizada}"
            # ESTUDO L153: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
            ).strip()

            # ESTUDO L155: Executa esta instrução do projeto: escritor.writerow(.
            escritor.writerow(
                # ESTUDO L156: Executa esta instrução do projeto: {.
                {
                    # ESTUDO L157: Executa esta instrução do projeto: 'id': id_chamado,.
                    "id": id_chamado,
                    # ESTUDO L158: Executa esta instrução do projeto: 'titulo_higienizado': titulo_higienizado,.
                    "titulo_higienizado": titulo_higienizado,
                    # ESTUDO L159: Executa esta instrução do projeto: 'descricao_higienizada': descricao_higienizada,.
                    "descricao_higienizada": descricao_higienizada,
                    # ESTUDO L160: Executa esta instrução do projeto: 'texto_final_higienizado': texto_final_higienizado,.
                    "texto_final_higienizado": texto_final_higienizado,
                    # ESTUDO L161: Executa esta instrução do projeto: 'categoria': categoria,.
                    "categoria": categoria,
                    # ESTUDO L162: Executa esta instrução do projeto: 'prioridade': prioridade,.
                    "prioridade": prioridade,
                # ESTUDO L163: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
                }
            # ESTUDO L164: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
            )
            # ESTUDO L165: Calcula/define o valor de total_validas + para ser usado nas próximas etapas.
            total_validas += 1

    # ESTUDO L167: Exibe uma mensagem no terminal para orientar quem está executando o projeto.
    print("Higienização com remoção de preposições finalizada.")
    # ESTUDO L168: Exibe uma mensagem no terminal para orientar quem está executando o projeto.
    print(f"Linhas lidas: {total_linhas}")
    # ESTUDO L169: Exibe uma mensagem no terminal para orientar quem está executando o projeto.
    print(f"Linhas válidas processadas: {total_validas}")
    # ESTUDO L170: Exibe uma mensagem no terminal para orientar quem está executando o projeto.
    print(f"Linhas inválidas ignoradas: {total_invalidas}")
    # ESTUDO L171: Exibe uma mensagem no terminal para orientar quem está executando o projeto.
    print(f"Arquivo gerado: {caminho_saida}")

# ESTUDO L173: Garante que o bloco abaixo só rode quando este arquivo for executado diretamente.
if __name__ == "__main__":
    # ESTUDO L174: Fecha ou continua uma estrutura de dados/chamada iniciada em linhas anteriores.
    higienizar_arquivo()
