import re
import random

# TODO：设计几条“正则模式 → 候选回复”的规则。先用 “I need sleep” 试一条。
# 想一想：正则的捕获组该取出哪一段？回复模板里的 {0} 应该填入什么？
matched_patern={
    r'I do (.*) at my job':[
        'Why do you do {0}?',
        'What about the others?',
        'Is ok to do {0} at your job'
    ],
    r'I love (.*)':[
        'I love {0} too.',
        'That\'s great, {0} makes you happy.',
        'Except{0}, you can also find another hobby.'
    ],
    r'I feel (.*)':[
        'Why do you feel {0}?',
        'How long have you been{0}?',
        'How do you feel about being {0}?'
    ],
    r'I need (.*)': [
        "Why do you need {0}?",
        "Would it really help you to get {0}?",
        "Are you sure you need {0}?"
    ],
    r'Why don\'t you (.*)\?': [
        "Do you really think I don't {0}?",
        "Perhaps eventually I will {0}.",
        "Do you really want me to {0}?"
    ],
    r'Why can\'t I (.*)\?': [
        "Do you think you should be able to {0}?",
        "If you could {0}, what would you do?",
        "I don't know -- why can't you {0}?"
    ],
    r'I am (.*)': [
        "Did you come to me because you are {0}?",
        "How long have you been {0}?",
        "How do you feel about being {0}?"
    ],
    r'.* mother .*': [
        "Tell me more about your mother.",
        "What was your relationship with your mother like?",
        "How do you feel about your mother?"
    ],
    r'.* father .*': [
        "Tell me more about your father.",
        "How did your father make you feel?",
        "What has your father taught you?"
    ],
    r'.*':[
        "Tell me more.",
        "Let's change focus a bit... Tell me about your family.",
        "Can you elaborate on that?"
    ]
}
pronoun_swap={
    "i":"you","you":"i","me": "you", "my": "your",
    "am": "are", "are": "am", "was": "were", "i'd": "you would",
    "i've": "you have", "i'll": "you will", "yours": "mine",
    "mine": "yours"
}
#实现上下文记忆
memory=[]
# TODO：为捕获到的短语设计代词转换。用 “my book” 检查人称是否转换、book 是否保留。
def swap_pron(recognized):
    words=recognized.lower().split()
    swaped_words=[pronoun_swap.get(word,word) for word in words]
    return " ".join(swaped_words)


# TODO：编写生成回复的函数。按顺序尝试规则，匹配后随机选一条候选回复，
# 再把转换后的短语填进模板。为没有匹配到规则的输入准备一句默认回复。
def response(user_input):
    for pattern,responses in matched_patern.items():
        match=re.search(pattern,user_input,flags=re.I)
        if match:
            recognized=match.group(1) if match.groups() else ''
            swaped_pron=swap_pron(recognized)
            memory.append(swaped_pron)
            response=random.choice(responses).format(swaped_pron)
            init_str="I have konwn your "
            for mem in memory:
                init_str=init_str+" "+mem+", "
            return init_str+","+response
    return random.choice(matched_patern[r'.*'])
if __name__=='__main__':
    print("Eliza:Hello,I'm you emotional paterner, what can i do for you?")
    while(True):
        user_input=input("you:")
        # TODO：在这里处理退出指令，再调用回复函数并打印结果。
        # 手动试三种输入：能匹配规则的句子、无匹配的句子、退出指令。
        if user_input.lower() in ['quit','exit','bye']:
            print("Eliza:I'm glad to help you!")
            break
        response_for_user=response(user_input)
        print("Eliza:"+response_for_user)

            
        
