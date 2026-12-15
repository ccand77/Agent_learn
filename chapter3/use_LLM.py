#%%
import torch
from transformers import AutoModelForCausalLM,AutoTokenizer
#%%
model_id= "Qwen/Qwen1.5-0.5B-Chat"
device="cuda" if torch.cuda.is_available() else "cpu"
print(f"Using device: {device}")
tokenizer=AutoTokenizer.from_pretrained(model_id)
model=AutoModelForCausalLM.from_pretrained(model_id).to(device)
#%%
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "你好，为我设计一个咖啡店名称。"}
]
#%%
text=tokenizer.apply_chat_template(
    messages,tokenize=False,add_generation_prompt=True
)
print(text)
#%%
model_inputs=tokenizer([text],return_tensors="pt").to(device)
print(model_inputs)
#%%
generated_ids = model.generate(
    model_inputs.input_ids,
    max_new_tokens=512
)
generated_ids = [
    output_ids[len(input_ids):] for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
]
# 解码生成的 Token ID
response = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)[0]
print("\n模型的回答:")
print(response)

# %%
