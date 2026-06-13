from langchain_core.messages import HumanMessage

from agents.kaggle_data_loader_agent import agent


def invoke_agent(user_input: str):

    response = agent.invoke(
        {
            "messages": [
                HumanMessage(content=user_input)
            ]
        }
    )

    return response


if __name__ == "__main__":

    result = invoke_agent(
        "Search Kaggle admission for gen Z datasets and download the best one."
    )

    print("\n=== AGENT RESPONSE ===\n")

    for msg in result["messages"]:
        print(msg)
        print("-" * 80)