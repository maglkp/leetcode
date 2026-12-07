class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        offset = 48
        # num1 as the longer one goes on top
        if len(num2) > len(num1):
            num1, num2 = num2, num1

        acc_row = []
        for j in range(1, len(num2) + 1):
            b = ord(num2[-j]) - offset

            carry = 0
            curr_row = [0] * (j - 1)
            for i in range(1, len(num1) + 1):
                a = ord(num1[-i]) - offset
                carry, val = divmod(a * b + carry, 10)
                curr_row = [val] + curr_row
            if carry != 0:
                curr_row = [carry] + curr_row

            # add curr_row to acc_row
            # pad with zeroes so that lengths are the same
            if len(acc_row) < len(curr_row):
                acc_row = [0] * (len(curr_row) - len(acc_row)) + acc_row
            elif len(curr_row) < len(acc_row):
                curr_row = [0] * (len(acc_row) - len(curr_row)) + curr_row

            carry = 0
            for k in range(1, len(acc_row) + 1):
                carry, val = divmod(acc_row[-k] + curr_row[-k] + carry, 10)
                acc_row[-k] = val
            if carry > 0:
                acc_row = [carry] + acc_row



curr_row = [1, 2, 3]
acc_row = [9, 9]

# add curr_row to acc_row
# pad with zeroes so that lengths are the same
if len(acc_row) < len(curr_row):
    acc_row = [0] * (len(curr_row) - len(acc_row)) + acc_row
elif len(curr_row) < len(acc_row):
    curr_row = [0] * (len(acc_row) - len(curr_row)) + curr_row

carry = 0
for k in range(1, len(acc_row) + 1):
    carry, val = divmod(acc_row[-k] + curr_row[-k] + carry, 10)
    acc_row[-k] = val
if carry > 0:
    acc_row = [carry] + acc_row


print(acc_row)