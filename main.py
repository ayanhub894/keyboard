possiblities = ["", ",","abc","def","ghi","jkl","mno","pqrs","tuv","wxyz"] 

def comb(pos,curr,output,n): 
    if curr == n: 
        print(*output, sep=",")
        return 
    for i in range(len(possiblities[pos[curr]])):  
        output.append(possiblities[pos[curr]][i]) 
        comb(pos,curr+1,output,n) 
        output.pop()   

    if pos[curr] == 0 or pos[curr] == 1: 
        return

combinations = [2,3,2]  
n = len(combinations) 
comb(combinations,0,[],n)