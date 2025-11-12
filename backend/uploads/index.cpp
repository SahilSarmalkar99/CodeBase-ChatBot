#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include <algorithm>

using namespace std;

// A simple Greeter class
class Greeter {
private:
    string name;
public:
    Greeter(string userName) {
        name = userName;
    }

    void sayHello() {
        cout << "Hello, " << name << "! Welcome to the world of C++." << endl;
    }

    void showAsciiArt() {
        cout << "\nHere's a pattern for you:\n";
        for (int i = 1; i <= 5; ++i) {
            for (int j = 1; j <= i; ++j)
                cout << "* ";
            cout << endl;
        }
    }
};

// A function that reverses a string
string reverseString(const string &str) {
    string reversed = str;
    reverse(reversed.begin(), reversed.end());
    return reversed;
}

int main() {
    cout << "Enter your name: ";
    string userName;
    getline(cin, userName);

    Greeter greet(userName);
    greet.sayHello();
    greet.showAsciiArt();

    cout << "\nYour name reversed is: " << reverseString(userName) << endl;

    // A simple vector demo
    vector<int> numbers = {1, 2, 3, 4, 5};
    cout << "\nNumbers in vector: ";
    for (int num : numbers)
        cout << num << " ";
    cout << endl;

    int sum = 0;
    for (int num : numbers)
        sum += num;

    cout << "Sum of numbers: " << sum << endl;

    cout << "\nProgram ended successfully!" << endl;
    return 0;
}
