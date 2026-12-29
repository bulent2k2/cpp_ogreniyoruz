#include <iostream>
#include <string>
#include <vector>
using namespace std;

struct Hedef {
  string ad;
  double uzaklik;                         // metre
};

int main() {
  const double kalinlik0 = 0.1e-3;        // kâğıt: 0,1 mm
  const double isikYili = 9.4607e15;      // bir ışık yılı, metre

  vector<Hedef> hedefler = {
    {"Everest",           8849},
    {"Ay",                384400e3},
    {"Güneş",             149.6e9},
    {"Proksima Sentauri", 4.25 * isikYili},
    {"Andromeda",         2.5e6 * isikYili},
    {"Evren'in ucu",      46.5e9 * isikYili},
  };

  for (const Hedef& h : hedefler) {
    double kalinlik = kalinlik0;
    int kat = 0;
    while (kalinlik < h.uzaklik) {        // her katlamada kalınlık iki katına çıkar
      kalinlik *= 2;
      ++kat;
    }
    cout << h.ad << ": " << kat << " kat\n";
  }
}
