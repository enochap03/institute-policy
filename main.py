from APP.workflow.workflow import Workflow


def main():

    workflow = Workflow()

    while True:

        query = input("\nAsk your question (type exit to quit): ")

        if query.lower() == "exit":
            break

        response = workflow.process_query(query)

        print("\nAnswer:\n")
        print(response)


if __name__ == "__main__":
    main()