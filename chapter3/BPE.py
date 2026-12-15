import collections
import re


def get_stats(vocab):
    pair_temp=collections.defaultdict(int)
    for word,freq in vocab.items():
        symbols=word.split()
        for i in range(len(symbols)-1):
            pair_temp[(symbols[i],symbols[i+1])]+=freq
    return pair_temp
def merge_vocab(best,v_in):
    v_out={}
    biagram=re.escape(" ".join(best))
    pattern=re.compile(r'(?<!\S)'+biagram+r'(?!\S)')
    for word in v_in:
        w_out=pattern.sub("".join(best),word)
        print(w_out)
        v_out[w_out]=v_in[word]
    return v_out



vocab = {'h u g </w>': 1, 'p u g </w>': 1, 'p u n </w>': 1, 'b u n </w>': 1}
num_merges=4
for i in range(num_merges):
    pairs=get_stats(vocab)
    if not pairs:
        break
    best=max(pairs,key=pairs.get)
    vocab=merge_vocab(best,vocab)
    print(f"第{i+1}次合并: {best} -> {''.join(best)}")
    print(f"新词表（部分）: {list(vocab.keys())}")
    print("-" * 20)