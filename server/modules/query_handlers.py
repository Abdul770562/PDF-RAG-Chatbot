from logger import logger


def query_chain(chain, user_input: str):
    try:
        logger.debug(f"Running chain for input: {user_input}")

        result = chain.invoke(user_input)

        return {
            "response": result.content,
            "sources": []  # retriever sources optional (can add later)
        }

    except Exception:
        logger.exception("Error in query_chain")
        raise

