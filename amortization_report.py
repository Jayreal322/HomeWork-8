def calcPmt(P0, r, k, N):
    d = P0 / ((1 - (1 + r / k) ** (-N * k)) / (r / k))
    return d

def main():
    P0 = float(input("Enter amount financed: "))
    r = float(input("Enter annual interest rate as decimal, example 0.05 for 5%: "))
    k = int(input("Enter number of payments per year: "))
    N = int(input("Enter number of years: "))

    payment = calcPmt(P0, r, k, N)
    balance = P0
    total_payments = k * N

    print()
    print("Amortization Report")
    print("Payment  Payment Amount  Interest  Principal  Balance")
    print("------------------------------------------------------")

    for num in range(1, total_payments + 1):
        interest = balance * (r / k)
        principal = payment - interest
        balance = balance - principal

        if balance < 0:
            balance = 0

        print(num, 
              "$" + format(payment, ".2f"),
              "$" + format(interest, ".2f"),
              "$" + format(principal, ".2f"),
              "$" + format(balance, ".2f"))

main()
