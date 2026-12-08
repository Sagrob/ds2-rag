from load_sources import retrieve
import ollama

LANGUAGE_MODEL = 'hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF'

def main():
    question = input("Ask me about Dark Souls 2: ")
    retrieved_knowledge = retrieve(question)

    print("Retrieved knowledge:")
    for chunk, similarity in retrieved_knowledge:
        print(f" - (similarity: {similarity:.4f}) {chunk[:35]}...")  # print first 35 chars of each chunk

    relevant_chunks = [chunk for chunk, similarity in retrieved_knowledge if similarity > 0.6] # adjust threshold as needed
    formatted_context = "\n\n".join(
    [f"[Excerpt {i+1}]\n{chunk.strip()}" for i, chunk in enumerate(relevant_chunks)])

    instruction_prompt = f"""
            You are a Dark Souls 2 expert assistant. Answer the user's question using ONLY the facts provided inside the <context> tags below.

            INSTRUCTIONS:
            1. State the answer directly as an established fact, without meta-commentary or citations (never mention "context", "text", "information", or "provided").
            2. Keep the response concise, objective, and verbose.
            3. Answer in the exact same language as the user's question.
            4. If the <context> does not contain the answer, reply strictly with: "I don't know."

            EXAMPLE:
            <context>
            Page: Pyromancy Flame | Dark Souls 2 Wiki
            The Pyromancy Flame is a catalyst used to cast Pyromancies.
            </context>
            Question: What does the Pyromancy Flame cast?
            Answer: The Pyromancy Flame is a catalyst used to cast Pyromancies.

            ---

            <context>
            {formatted_context}
            </context>

            Question: {question}
            Answer:
        """

    stream = ollama.chat(
        model=LANGUAGE_MODEL,
        messages=[
            {'role': 'system', 'content': instruction_prompt},
            {'role': 'user', 'content': question},
    ],
        stream=True,
    )

    print(f"user question: {question}") 
    print("chatbot response:")
    for chunk in stream:
        print(chunk['message']['content'], end='', flush=True)

if __name__ == "__main__":
    main()