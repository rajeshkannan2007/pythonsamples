#include <stdio.h>

Recursive function to solve the Tower of Hanoi problem
void towerOfHanoi(int n, char from_rod, char to_rod, char aux_rod) {
    // Base case: if there is only one disk to move
    if (n == 1) {
        printf("Move disk 1 from rod %c to rod %c\n", from_rod, to_rod);
        return;
    }

    // Move n-1 disks from source to auxiliary, using target as temp
    towerOfHanoi(n - 1, from_rod, aux_rod, to_rod);

    // Move the nth disk from source to target
    printf("Move disk %d from rod %c to rod %c\n", n, from_rod, to_rod);

    // Move n-1 disks from auxiliary to target, using source as temp
    towerOfHanoi(n - 1, aux_rod, to_rod, from_rod);
}

int main() {
    int num_disks = 3; // Set the number of disks
    // A, B, C are the rods
    printf("The sequence of moves for %d disks is:\n", num_disks);
    towerOfHanoi(num_disks, 'A', 'C', 'B'); // Call the function to solve
    return 0;
}
