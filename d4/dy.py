import numpy as np  
np.random.seed(0)

x = np.random.randn(200000,50)
w = np.random.randn(50,)
b = 0.1
y = x @ w +b
print(x.shape)
print(w.shape)
print(y.shape)


feature_mean = x.mean(axis=0)
feature_std = x.std(axis = 0)

z = (x-feature_mean) / feature_std

print(z.shape)
print(z.mean(axis=0)[:5])
print(z.std(axis=0)[:5])

m = y > y.mean()

selected_mean = x[m].mean(axis=0)

print(m.shape)
print(x[m].shape)


a=np.random.randn(100000)

a_clip_loop = np.empty_like(a)

for i in range(a.shape[0]):
    if a[i]>1:
        a_clip_loop[i] = 1
    elif a[i]<-1:
        a_clip_loop[i] = -1
    else:
        a_clip_loop[i] = a[i]
        
a_clip_vec = np.clip(a, -1, 1)     
assert np.allclose(a_clip_loop, a_clip_vec)       
    
    
M =  np.random.randn(100000,50)
row_sum = M.sum(axis=1) 
rowsafesums = np.where(row_sum==0 ,1 ,row_sum)  
Mnorm = M/rowsafesums



s = np.random.randn(200000)
w = 20
# cant understand windowsum

