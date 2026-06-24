#import string
def main():
    training_text=("low lower newest widest new learn news"
        "dear friend learned how player runner newest big bigger"
        "learning running saying playing low lower learn faster"
        "fastest runner new big saying ")            #train text

    training_text=training_text.split()
    training_text=[word for word in training_text]
    learning_list=[]
    for word in training_text:
        char=list(word)
        char.append("</w>")                                 # mark end of word
        learning_list.append(char)
    vocabulary=[]

    for word in learning_list:                            #filling vocabulary(primary step)
        for token in word:
            if token not in vocabulary:
                vocabulary.append(token)

    k=int(input("select a k: "))
    merge_rule=[]                                          #stores learned merge rules
    for i in range(k):                                       #training phase
        char= findbest(learning_list)
        if char==None:
            print("No more merges possible")
            break
        y=char.split()
        merge_rule.append((y[0],y[1]))
        char=char.replace(" ","")
        learning_list= merge(learning_list,char)
        vocabulary.append(char)                                
    
    apply_bpe(merge_rule)
    


def apply_bpe(merge_rule):                                             #apply bpe on test text
    test_text="""low lower lowest newer newest
         fast faster fastest big bigger biggest
         play player playing played run runner running ran"""          #test text-you can change it
    
    test_text=test_text.split()
    test_text=[list(word) for word in test_text]
    for word in test_text:
        word.append("</w>")
    

    for pair in merge_rule:                                                     
        for word in test_text:
            i=0
            while i<(len(word)-1):
                if pair[0]==word[i] and pair[1]==word[i+1]:
                    word[i]=word[i]+word[i+1]
                    word.pop(i+1)
                else:
                    i=i+1    
                
    print(test_text)
        
    
    


def merge(learning_list,char):          #function for merging most frequent pair
    for word in learning_list:
        i=0
        while i<len(word)-1:
            if word[i]+word[i+1]==char:
                word[i]=word[i]+word[i+1]
                word.pop(i+1)
            else:    
                i=i+1

    return learning_list

def findbest(learning_list):                #function for finding most frequent pair
    best={}
    for word in learning_list:
        for i in range (len(word)-1):
            char=word[i]+" "+word[i+1]
            if char in best:
                best[char]+=1
            else:
                best[char]=1
    if len(best)==0:
        return None
    return max(best,key=best.get)
    
if __name__=='__main__':
    main()
