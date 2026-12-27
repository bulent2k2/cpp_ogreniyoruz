// IV-6-K2 · Kâğıdı kaç kere katlamalı?
// Keşif alıştırması: beklenen çıktı yok. Kitapçığın 35-katlama.cpp'siyle
// başlayın; buraya kendi sürümünüzü yazın.
#include <cmath>
#include <iostream>
using namespace std;

int katSayisi(double kalinlik0, double uzaklik) {
  // 1) döngüyle: kalınlığı her turda ikiyle çarpın, uzaklığı geçince durun
  return 0;
}

int katSayisiLog(double kalinlik0, double uzaklik) {
  // 2) döngüsüz: log2 ile; sınır durumuna dikkat (uzaklık tam 2^n katıysa?)
  return 0;
}

int main() {
  // 3) iki işlev her hedef için aynı yanıtı vermeli: assert ile sınayın
  cout << "Ay: " << katSayisi(0.1e-3, 384400e3) << " kat\n";
}
