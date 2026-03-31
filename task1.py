my_poly = {0: -10, 2: 3, 4: 1}
def evaluate_polynomial(poly_dict, x):
    p_x = 0
    for k, v in poly_dict.items():
        p_x += v*pow(x, k)

    return p_x

print(evaluate_polynomial(my_poly, 2))
print(evaluate_polynomial(my_poly, -1.5))
