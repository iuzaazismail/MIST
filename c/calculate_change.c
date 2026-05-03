#include <stdio.h>
#include <stdlib.h>

int main(int argc, char *argv[]) {
    if (argc < 3) {
        fprintf(stderr, "Usage: %s <total_cost> <amount_paid>\n", argv[0]);
        return 1;
    }
    double total = atof(argv[1]);
    double paid  = atof(argv[2]);
    double change = paid - total;

    if (change < 0) {
        printf("Amount insufficient by %.2f\n", -change);
        return 2;
    } else {
        printf("Change due: %.2f\n", change);
        return 0;
    }
}