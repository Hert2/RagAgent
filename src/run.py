from agent.RagAgent import agent

if __name__ == "__main__":
    query = "文件中，母亲在信封背面写的那句话是什么"
    message={"role":"user","content":query}
    ans = agent.invoke({"messages":[message]})
    # print(ans)
    print(ans['messages'][-1].content)