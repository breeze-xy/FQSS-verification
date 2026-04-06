import random
import sympy


def finite_field_inverse(a, d):
    """在有限域F_d中求a的乘法逆元，d是素数"""
    if a == 0:
        raise ValueError("0没有乘法逆元")
    return pow(a, -1, d)  # 费马小定理


def compute_c1_c2(d):
    """计算c1和c2在有限域F_d中的值"""
    c1 = (d - 2) * (d - 3) * finite_field_inverse(-1, d) * finite_field_inverse(-2, d) % d
    c2 = (d - 1) * (d - 3) * 1 * finite_field_inverse(-1, d) % d
    return c1, c2


def Alice_generates_s1_s2(d, c1, c2):
    """Alice生成秘密参数s1, s2"""
    while True:
        s1 = random.randint(1, d - 1)  # s1 ≠ 0
        s2 = random.randint(1, d - 1)  # s2 ≠ 0

        # 计算c2的逆元
        c2_inv = finite_field_inverse(c2, d)

        # 检查约束条件（方程(1.1)）: s2 ≠ c1 * c2_inv * s1,
        right_side = (c1 * c2_inv * s1) % d
        if s2 != right_side:
            return s1, s2


def Bob_p_selects_z1_z2(d, c1, c2):
    """不诚实参与者Bob_p选取参数z1, z2"""
    while True:
        z1 = random.randint(1, d - 1)  # z1 ≠ 0
        z2 = random.randint(1, d - 1)  # z2 ≠ 0

        # 计算c2的逆元
        c2_inv = finite_field_inverse(c2, d)

        # 检查约束条件（方程(1.8)）: z2 ≠ -c1 * c2_inv * z1
        right_side = (-c1 * c2_inv * z1) % d
        if z2 != right_side:
            return z1, z2


def check_verfication(s1, s2, z1, z2, d):
    """检查欺骗行为是否通过验证: (s1+z1)*(s2+z2) = s1*s2(方程（1.3）)"""
    left_side = ((s1 + z1) % d) * ((s2 + z2) % d) % d
    right_side = (s1 * s2) % d
    return left_side == right_side


def simulate_verfication(d, num_trials):
    """模拟验证机制，返回验证机制的漏判率"""
    pass_verfication = 0
    for i in range(num_trials):
        z1, z2 = Bob_p_selects_z1_z2(d, c1, c2)  # 不诚实参与者Bob_p选取参数z1, z2
        if (s1 + z1) % d == 0:  # 判断z1是否属于D1‘,见定理3.4的步骤（2）
            i = i + 1
        else:
            # 检查选取的z2是否符合条件（方程（1.1）（1.6）），检查验证机制是否漏判
            z2_1 = (finite_field_inverse(s1 + z1, d) * -z1 * c1 * finite_field_inverse(c2, d) * s1) % d
            if z2 != z2_1 and check_verfication(s1, s2, z1, z2, d):
                pass_verfication += 1

    undetected_rate = pass_verfication / num_trials
    return undetected_rate


def theoretical_undetected_rate(d):
    theor_undetected_rate = (d - 3) / ((d - 1) * (d - 2))
    return theor_undetected_rate


# d = 17
# c1, c2 = compute_c1_c2(d)
# s1, s2 = Alice_generates_s1_s2(d, c1, c2)  # Alice生成秘密参数s1, s2
# print(c1, c2)
# print(s1, s2)
#
# print(simulate_verfication(17, 1000), simulate_verfication(17, 1000) - theoretical_undetected_rate(17))
# print(simulate_verfication(17, 10000), simulate_verfication(17, 10000) - theoretical_undetected_rate(17))
# print(simulate_verfication(17, 100000), simulate_verfication(17, 100000) - theoretical_undetected_rate(17))
# print(simulate_verfication(17, 1000000), simulate_verfication(17, 1000000) - theoretical_undetected_rate(17))


d = 97
c1, c2 = compute_c1_c2(d)
s1, s2 = Alice_generates_s1_s2(d, c1, c2)  # Alice生成秘密参数s1, s2
print(c1, c2)
print(s1, s2)

print(simulate_verfication(97, 1000), simulate_verfication(97, 1000) - theoretical_undetected_rate(97))
print(simulate_verfication(97, 10000), simulate_verfication(97, 10000) - theoretical_undetected_rate(97))
print(simulate_verfication(97, 100000), simulate_verfication(97, 100000) - theoretical_undetected_rate(97))
print(simulate_verfication(97, 1000000), simulate_verfication(97, 1000000) - theoretical_undetected_rate(97))
