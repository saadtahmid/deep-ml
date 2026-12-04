import numpy as np
def area_change(matrix):
    # matrix: [[a, b], [c, d]]; the across arrow lands on [a, c],
    # the up arrow on [b, d]
    # return how many times areas get bigger (negative if flipped over)
    across=[]
    up=[]
    across.append(matrix[0][0])
    across.append(matrix[1][0])
    up.append(matrix[0][1])
    up.append(matrix[1][1])
    a=(np.cross(across,up))
    ans=np.linalg.norm(a)
    
    return a  
    

