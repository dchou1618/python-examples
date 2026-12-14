from math import gcd

def maxPoints(points: list[list[int]]) -> int:
    point_count = len(points)
    if point_count <= 2:
        return point_count

    best_count = 0
    for i in range(point_count):
        if point_count - i <= best_count:
            break
        d = dict()
        for j in range(i+1, point_count):
            x1,y1 = points[i]
            x2,y2 = points[j]
            diff1, diff2 = x2-x1, y2-y1
            # handle negative slope
            if diff1 < 0 or (diff1 == 0 and diff2 < 0):
                diff1 = -diff1
                diff2 = -diff2
            gcd_val = gcd(diff1, diff2)
            gcd_diff1 = diff1//gcd_val
            gcd_diff2 = diff2//gcd_val
            d[(gcd_diff1, gcd_diff2)] = d.get((gcd_diff1, gcd_diff2), 0)+1
            best_count = max(best_count, d[(gcd_diff1, gcd_diff2)] + 1)
    return best_count
            


