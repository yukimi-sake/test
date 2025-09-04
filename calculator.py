from operator import add, sub, mul, floordiv


def main(exp: str):

    oper_dict = { '+': add, '-': sub, '*': mul, '/': floordiv}

    exp = exp.replace(' ', '')

    try:
        for i in range(1, len(exp)):
            if not exp[i].isdigit() and exp[i] in oper_dict:
                oper = exp[i]
                ind = i
                break

        if 0 < int(exp[:ind]) < 11 and 0 < int(exp[ind+1:]) < 11:
            operand_1 = exp[:ind]
            operand_2 = exp[ind+1:]

        if operand_1.isdigit() and operand_2.isdigit():
            res = oper_dict[oper](int(operand_1), int(operand_2))

        print(res)

    except:
        print('throws Exception')

main(input())
