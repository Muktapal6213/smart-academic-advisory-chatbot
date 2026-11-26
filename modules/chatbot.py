from sklearn.metrics.pairwise import cosine_similarity
from modules.embeddings import create_embeddings


def create_vector_store(chunks):

    embeddings, vectorizer = create_embeddings(chunks)

    return embeddings, vectorizer


def search_documents(
    query,
    chunks,
    embeddings,
    vectorizer,
    chunk_sources,
    chat_history=None
):

    # Build search query using previous conversation

    search_query = query

    if chat_history:

        previous_user_questions = []

        for message in chat_history[-6:]:

            if message["role"] == "user":

                previous_user_questions.append(
                    message["content"]
                )

        if previous_user_questions:

            search_query = (
                " ".join(previous_user_questions[-3:])
                + " "
                + query
            )


    # Convert query into TF-IDF vector

    query_embedding = vectorizer.transform([search_query])

    similarities = cosine_similarity(
        query_embedding,
        embeddings
    )[0]


    # Get top relevant document chunks

    top_indices = similarities.argsort()[-3:][::-1]

    results = []

    for i in top_indices:

        if similarities[i] > 0:

            results.append({

                "text": chunks[i],

                "source": chunk_sources[i],

                "score": float(similarities[i])

            })

    return results