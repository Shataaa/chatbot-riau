# =========================================================================
# chatbot.py
# Logika RAG Chatbot Cerita Rakyat Riau
# =========================================================================


import pickle
import faiss
import numpy as np
import os
from sentence_transformers import SentenceTransformer



# =========================================================================
# LOAD MODEL EMBEDDING
# =========================================================================


print("Memuat embedding model...")


embedding_model = SentenceTransformer(
    "intfloat/multilingual-e5-base"
)


print("Embedding model siap")



# =========================================================================
# LOAD VECTOR DATABASE
# =========================================================================


print("Memuat FAISS index...")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INDEX_PATH = os.path.join(
    BASE_DIR,
    "cerita_rakyat_riau.index"
)

faiss_index = faiss.read_index(INDEX_PATH)



print(
    "Jumlah vector:",
    faiss_index.ntotal
)



# =========================================================================
# LOAD METADATA
# =========================================================================


METADATA_PATH = os.path.join(
    BASE_DIR,
    "chunk_metadata.pkl"
)

with open(
    METADATA_PATH,
    "rb"
) as f:

    chunk_metadata = pickle.load(f)



print("Metadata siap")



# =========================================================================
# DAFTAR CERITA
# =========================================================================


def get_story_list():

    judul = sorted(
        list(
            set(
                [
                    x["judul"]
                    for x in chunk_metadata
                ]
            )
        )
    )


    return judul




# =========================================================================
# RETRIEVAL FAISS
# =========================================================================


def retrieve_context(
        query,
        k=3,
        threshold=0.80
):


    prepared_query = f"query: {query}"



    query_embedding = embedding_model.encode(

        [prepared_query],

        normalize_embeddings=True

    )



    query_embedding = np.array(
        query_embedding
    ).astype("float32")



    scores, indices = faiss_index.search(

        query_embedding,

        k

    )



    top_score = scores[0][0]



    if top_score < threshold:

        return None, top_score



    retrieved = []

    used_titles = set()



    for idx in indices[0]:


        if idx == -1:

            continue



        doc = chunk_metadata[idx]



        if doc["judul"] not in used_titles:


            retrieved.append(doc)


            used_titles.add(
                doc["judul"]
            )



    return retrieved, top_score




# =========================================================================
# DOMAIN RESTRICTION
# =========================================================================


kata_kunci_domain = [


    "cerita",

    "rakyat",

    "riau",


    "tokoh",

    "karakter",


    "ringkasan",

    "sinopsis",

    "isi",


    "konflik",


    "penyelesaian",

    "akhir",


    "pesan moral",

    "amanat",


    "latar",

    "tempat",

    "waktu",


    "daftar",

    "judul",


    "raja",

    "putri",

    "bujang",

    "malin",

    "kari",

    "datuk"

]



def is_domain_query(query):


    query = query.lower()



    return any(

        kata in query

        for kata in kata_kunci_domain

    )




# =========================================================================
# INTENT DETECTION
# =========================================================================


def detect_intent(query):


    q = query.lower()



    if "daftar" in q:

        return "daftar"



    if (
        "tokoh" in q
        or "karakter" in q
    ):

        return "tokoh"



    if (
        "ringkasan" in q
        or "sinopsis" in q
        or "rangkuman" in q
    ):

        return "ringkasan"



    if "konflik" in q:

        return "konflik"



    if (
        "penyelesaian" in q
        or "akhir cerita" in q
    ):

        return "penyelesaian"



    if (
        "pesan moral" in q
        or "amanat" in q
        or "hikmah" in q
    ):

        return "pesan_moral"



    if (
        "latar tempat" in q
        or "tempat kejadian" in q
        or "lokasi" in q
    ):

        return "latar_tempat"



    if (
        "latar waktu" in q
        or "kapan terjadi" in q
    ):

        return "latar_waktu"



    return "semantic"




# =========================================================================
# RESPONSE GENERATION
# =========================================================================


def generate_response(
        query,
        contexts
):


    if not is_domain_query(query):

        return (

            "Maaf, saya hanya dapat menjawab "
            "pertanyaan tentang cerita rakyat Riau."

        )



    intent = detect_intent(query)



    # ==============================
    # DAFTAR CERITA
    # ==============================

    if intent == "daftar":


        daftar = get_story_list()


        hasil = (
            "Daftar cerita rakyat Riau yang tersedia:\n\n"
        )


        for i, judul in enumerate(
            daftar,
            1
        ):

            hasil += (
                f"{i}. {judul}\n"
            )


        return hasil




    if contexts is None:


        return (

            "Maaf, informasi tersebut belum ditemukan "
            "dalam database cerita rakyat Riau."

        )



    doc = contexts[0]


    judul = doc["judul"]




    # ==============================
    # TOKOH
    # ==============================

    if intent == "tokoh":


        hasil = (
            f"Tokoh cerita {judul}:\n\n"
        )


        if doc["tokoh"]:


            for t in doc["tokoh"]:

                hasil += (

                    f"- {t.get('nama','-')} "
                    f"({t.get('peran','-')})\n"

                )

        else:

            hasil += "Data tokoh belum tersedia."



        return hasil




    # ==============================
    # RINGKASAN
    # ==============================

    if intent == "ringkasan":


        return (

            f"Ringkasan cerita {judul}:\n\n"

            f"{doc.get('ringkasan','Data belum tersedia')}"

        )




    # ==============================
    # KONFLIK
    # ==============================

    if intent == "konflik":


        return (

            f"Konflik cerita {judul}:\n\n"

            f"{doc.get('konflik','Data belum tersedia')}"

        )




    # ==============================
    # PENYELESAIAN
    # ==============================

    if intent == "penyelesaian":


        return (

            f"Penyelesaian cerita {judul}:\n\n"

            f"{doc.get('penyelesaian','Data belum tersedia')}"

        )




    # ==============================
    # PESAN MORAL
    # ==============================

    if intent == "pesan_moral":


        moral = doc.get(
            "pesan_moral",
            []
        )


        if isinstance(moral,list):

            moral = "\n".join(
                [
                    f"- {x}"
                    for x in moral
                ]
            )


        return (

            f"Pesan moral cerita {judul}:\n\n"

            f"{moral}"

        )




    # ==============================
    # LATAR TEMPAT
    # ==============================

    if intent == "latar_tempat":


        return (

            f"Latar tempat cerita {judul}:\n\n"

            f"{doc.get('latar_tempat','Data belum tersedia')}"

        )




    # ==============================
    # LATAR WAKTU
    # ==============================

    if intent == "latar_waktu":


        return (

            f"Latar waktu cerita {judul}:\n\n"

            f"{doc.get('latar_waktu','Data belum tersedia')}"

        )




    # ==============================
    # SEMANTIC RETRIEVAL
    # ==============================


    teks = ""


    for c in contexts:

        teks += (

            "\n--- Bagian cerita ---\n"

            + c["chunk"]

        )



    return (

        f"Berdasarkan cerita {judul}:\n\n"

        f"{teks}"

    )




# =========================================================================
# MAIN CHAT FUNCTION
# =========================================================================


def chat(query):


    contexts, score = retrieve_context(
        query
    )


    answer = generate_response(

        query,

        contexts

    )



    recommendations = []



    if contexts:


        judul = contexts[0]["judul"]


        recommendations = [

            f"Ringkasan cerita {judul}",

            f"Siapa tokoh cerita {judul}?",

            f"Apa konflik cerita {judul}?",

            f"Apa pesan moral cerita {judul}?"

        ]


    else:


        recommendations = [

            "Daftar cerita rakyat Riau",

            "Apa saja cerita rakyat yang tersedia?"

        ]



    return {


        "answer": answer,


        "score": float(score),


        "recommendations": recommendations


    }