#include <stdio.h>

#define MOD 1000000007

long long mod_pow(long long base, long long exp, long long mod) {
    long long result = 1;
    base = base % mod;

    while (exp > 0) {
        if (exp % 2 == 1) {
            result = (result * base) % mod;
        }
        base = (base * base) % mod;
        exp /= 2;
    }

    return result;
}

int main() {
    int qtd_tests;
    scanf("%d", &qtd_tests);

    for (int i = 0; i < qtd_tests; i++) {
        long long qtd_car, qtd_churros;
        scanf("%lld %lld", &qtd_car, &qtd_churros);

        long long money = mod_pow(qtd_car, qtd_churros, MOD);
        printf("%lld\n", money);
    }

    return 0;
}