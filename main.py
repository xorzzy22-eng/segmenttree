input = [1,0,6,4,0,2,1]

n = len(input);
size = 1
while size < n:
    size = size*2

tree = [[0, 0] for _ in range(size*2)]
print(tree)
def build(arr):
    for i in range(n):
        if arr[i] != 0:
            time = i+2*(arr[i]-1)
        else:
            time = 0
        tree[size + i][0] = arr[i]
        tree[size + i][1] = time

    for i in range(size - 1, 0, -1):
        tree[i][0] = tree[i*2][0]+tree[(i*2)+1][0]
        tree[i][1] = max(tree[i * 2][1]+(2*tree[2*i + 1][0]),tree[(i * 2) + 1][1])



def updateTreeNode(p, value):
    difference = value - tree[p + size][0]
    tree[p + size][0] = value
    if value == 0:
        tree[p + size][1]= 0
    else:
        tree[p + size][1] = p+2*(value-1)
    i = p+size
    while i > 1:

        i = i // 2
        tree[i][0] = tree[i][0] + difference
        tree[i][1] = max(tree[i * 2][1]+(2*tree[2*i + 1][0]),tree[(i * 2) + 1][1])




def query(l, r):
    res = 0

    l += n
    r += n

    while l < r:

        if (l & 1):
            res += tree[l]
            l += 1

        if (r & 1):
            r -= 1;
            res += tree[r]

        l >>= 1
        r >>= 1

    return res

build(input)
print(tree)
updateTreeNode(4,1)
print(tree)