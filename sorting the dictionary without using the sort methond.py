a={
    "anjna":67,
    "chi":98,
    "op":64,
    "df":76
}
c=0
for i,j in a.items():
    c=c+1
vp={}
v=c
while v>0:
    h=float('inf')
    vv=""
    for i,j in a.items():
        if j<h:
            h=j
            vv=i
    vp[vv]=h
    del a[vv]
    v=v-1
print(vp)
