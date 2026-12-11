#include <stdio.h>
int main () {
int Sepatu_A=400000;
int Sepatu_B=350000;

printf("Harga sepatu A adalah %d\n", Sepatu_A);
printf("Harga Sepatu B adalah %d\n",Sepatu_B);
printf("Sepatu A mendapat diskon 13%% sehingga harganya menjadi %d\n",Sepatu_A-(Sepatu_A*13/100) );
printf("Sepatu B mendapat diskon 21%% sehingga harganya menjadi %d\n",Sepatu_B-(Sepatu_B*21/100) );
return 0;
}