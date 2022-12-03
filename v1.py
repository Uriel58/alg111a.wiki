coefs = [[5, 7, 9, 2, 1],
        [18, 4, -9, 10, 12],
        [4, 7, 3, 8, 5],
        [5, 13, 15, 3, -7]]

maxs = [250,  285, 211, 315] 

unknowns = [0,0,0,0,0]

cost_fn = [7, 8, 2, 9, 6]
yy = 0
for x1 in range (20):
    m1 = x1 * 5
    k1 = x1 * 18
    h1 = x1 * 4
    j1 = x1 * 5
    for x2 in range (20):
        m2 = x2 * 7
        k2 = x2 * 4
        h2 = x2 * 7
        j2 = x2 * 13
        for x3 in range (20):
            m3 = x3 * 9
            k3 = x3 * -9
            h3 = x3 * 3
            j3 = x3 * 15
            for x4 in range (20):
                m4 = x4 * 2
                k4 = x4 * 10
                h4 = x4 * 8
                j4 = x4 * 3
                for x5 in range (20):
                    m5 = x5 * 1
                    k5 = x5 * 12
                    h5 = x5 * 5
                    j5 = x5 * -7
                    if(m1+m2+m3+m4+m5 <=250 and k1+k2+k3+k4+k5 <=285 and h1+h2+h3+h4+h5 <=211 and j1+j2+j3+j4+j5 <= 315):
                        zz = 7 * x1 + 8 * x2 + 2 * x3 + 9 * x4 + 6 * x5
                        if(zz > yy):
                            yy = zz
                           

print("max=",yy)
