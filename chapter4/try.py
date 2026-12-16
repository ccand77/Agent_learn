import os
from openai import OpenAI
from dotenv import load_dotenv
from typing import List, Dict

# 加载 .env 文件中的环境变量
load_dotenv()

class HelloAgentsLLM:
    def __init__(self,model:str=None,apiKey:str=None,baseUrl:str=None,
                 timeout:int=None):
        self.model=model or os.getenv("MODEL_NAME")
        apiKey=apiKey or os.getenv("OPENAI_API_KEY")
        baseUrl=baseUrl or os.getenv("OPENAI_BASE_URL")
        timeout=timeout or int(os.getenv("LLM_TIMEOUT",60))

        if not all([self.model,apiKey,baseUrl,timeout]):
        #为什么不用self?
            raise ValueError("模型ID、API密钥和服务地址必须被提供或在.env文件中定义。")
        self.client=OpenAI(api_key=apiKey,base_url=baseUrl,timeout=timeout)

    def think(self,messages:List[Dict[str,str]],temperatur:float=0)->str:
        """
        调用大模型进行思考
        """
        print(f"🧠 正在调用 {self.model} 模型...")

        try:
            response=self.client.chat.completions.create(model=self.model,messages=messages,
                                                         temperature=temperatur,stream=True)
            print("✅️ 大模型响应成功！")
            collection_content=[]
            for chunck in response:
                if not chunck.choices:
                    continue
                content=chunck.choices[0].delta.content or ""
                print(content,end="",flush=True)
                collection_content.append(content)
            print()
            return "".join(collection_content)
        except Exception as e:
            print("❌️ 调用LLM API时发生错误！")
            return None

if __name__=="__main__":
    try:
        llm_client=HelloAgentsLLM()
        exampleMessages=[
            {"role": "system", "content": "You are a helpful assistant that writes Python code."},
            {"role": "user", "content": "写一个快速排序算法"}
        ]
        print("--- 调用LLM ---")
        responseText = llm_client.think(exampleMessages)
        # if responseText:
        #     print("\n\n--- 完整模型响应 ---")
        #     print(responseText)

    except ValueError as e:
        print(e)
        