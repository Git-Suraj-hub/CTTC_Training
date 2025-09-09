#include <iostream>
#include <cstdlib>
#include <ctime>

using namespace std;

int main() {
    // Seed the random number generator
    srand(time(0));
    int RandomNumber = rand() % 100 + 1;
    int a = 0;
    int b =0;
    while (a != RandomNumber) {
        cout << "Enter a number: ";
        cin >> a;
        
        if (a < RandomNumber) {
            cout << "You entered a smaller number. Try a larger number." << endl;
            b++;
        } else if (a > RandomNumber) {
            cout << "You entered a larger number. Try a smaller number." << endl;
            b++;
        } else {
            cout << "Got it! You guessed the correct number." << endl;
            cout<<"you try "<<b<<" times ";
        }
    }

    return 0;
}
