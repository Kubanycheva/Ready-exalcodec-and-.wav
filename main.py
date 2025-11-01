import csv
import random
import zipfile

# 📌 Маленькие C++ шаблоны (по 3–6 строк)
cpp_snippets = [
    '''#include <iostream>
int main() {
    std::cout << "Hello, World!";
    return 0;
}''',

    '''#include <iostream>
int main() {
    int a = 5, b = 3;
    std::cout << a + b;
    return 0;
}''',

    '''#include <iostream>
int main() {
    for(int i = 0; i < 5; i++)
        std::cout << i << " ";
    return 0;
}''',

    '''#include <iostream>
int main() {
    std::string name = "Tom";
    std::cout << "Hi, " << name;
    return 0;
}''',

    '''#include <iostream>
int main() {
    int x = 10;
    if(x > 5) std::cout << "Big";
    else std::cout << "Small";
    return 0;
}''',

    '''#include <iostream>
int square(int n) { return n * n; }
int main() {
    std::cout << square(4);
    return 0;
}''',

    '''#include <iostream>
int main() {
    int arr[3] = {1,2,3};
    for(int n : arr) std::cout << n << " ";
    return 0;
}''',

    '''#include <iostream>
int main() {
    int sum = 0;
    for(int i = 1; i <= 5; i++) sum += i;
    std::cout << sum;
    return 0;
}''',

    '''#include <iostream>
int main() {
    char c = 'A';
    std::cout << (int)c;
    return 0;
}''',

    '''#include <iostream>
int main() {
    std::cout << "C++ is cool!";
    return 0;
}'''
]

# 🧠 создаём CSV с 400 строк
with open('cpp_dataset.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['text', 'label'])
    for i in range(400):
        code = random.choice(cpp_snippets)
        writer.writerow([code, 'C++'])

# 📦 упаковываем в ZIP
with zipfile.ZipFile('cpp_dataset_small.zip', 'w', zipfile.ZIP_DEFLATED) as zipf:
    zipf.write('cpp_dataset.csv')

print("✅ Готово! Создан cpp_dataset_small.zip с 400 короткими примерами C++ кода.")
