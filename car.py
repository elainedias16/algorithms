qtd_tests : int
qtd_car : int
qtd_churros : int

qtd_tests = int(input())
m = pow(10, 9) + 7

for i in range(qtd_tests):
    qtd_car, qtd_churros = map(int, input().split())
    money =  (qtd_car ** qtd_churros) % m
    print(money)
  

   