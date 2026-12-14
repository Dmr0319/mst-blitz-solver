import sys
def main():
    data=list(map(int,sys.stdin.buffer.read().split()))
    if not data:return
    n,m=data[0],data[1];edges=[]
    it=iter(data[2:2+3*m])
    for u,v,w in zip(it,it,it):edges.append((w,u,v))
    edges.sort()
    parent=list(range(n));rank=[0]*n
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]];x=parent[x]
        return x
    total=0;used=0
    for w,u,v in edges:
        ru,rv=find(u),find(v)
        if ru!=rv:
            if rank[ru]<rank[rv]:ru,rv=rv,ru
            parent[rv]=ru
            if rank[ru]==rank[rv]:rank[ru]+=1
            total+=w;used+=1
            if used==n-1:break
    print(total if used==max(0,n-1) else -1)
if __name__=="__main__":main()
