

# Allegro & Alibaba Trend Analytics Bot 🚀

Zaawansowane, zautomatyzowane narzędzie analityczne przeznaczone dla importerów i sprzedawców e-commerce. Bot automatycznie przeczesuje najpopularniejsze oferty na platformie **Allegro**, wyciąga twarde dane sprzedażowe, a następnie mapuje je na globalne ceny hurtowe bezpośrednio z platformy **Alibaba** za pomocą inteligentnego silnika AI.

---

## ✨ Główne Funkcje

* **Scraping Trendów Allegro:** Pobiera TOP 5 najlepiej sprzedających się ofert z dowolnej wskazanej kategorii, analizując liczbę sprzedanych sztuk i ocen.
* **Smart Translation (PL -> EN):** Automatycznie oczyszcza polskie tytuły z szumu marketingowego i tłumaczy je w locie na język angielski za pomocą `deep-translator`.
* **Silnik Alibaba Pro Search:** Bot korzysta z najnowszego, głębokiego algorytmu wyszukiwania Alibaby (`Pro Search`), co gwarantuje wysoką celność wyników w porównaniu do standardowej wyszukiwarki.
* **Laserowy Filtr Alfanumeryczny:** Chroni raport przed "śmieciami" i akcesoriami. Jeśli produkt na Allegro ma w nazwie kod modelu (np. `G20`, `3100`, `F75`), bot bezwzględnie wymaga go od chińskich ofert.
* **Zaawansowany System Antyreklamowy:** Precyzyjnie wycina sponsorowane oferty (Ad/Sponsored), zbierając wyłącznie realne, organiczne oferty fabryk.
* **Tryb Nocny (Niezawodność):** Wyposażony w losowe przerwy (60-90s) symulujące zachowanie człowieka, co skutecznie zapobiega blokadom IP.
* **Auto-Save & Wybór Excel:** Wyniki są na bieżąco zapisywane i dopisywane do jednego, zbiorczego pliku `.xlsx` z automatycznym formatowaniem szerokości kolumn.

---

## 🛠️ Tech Stack

* **Język:** Python 3.x
* **Automatyzacja Przeglądarki:** Playwright (Chromium) via CDP Connection
* **Przetwarzanie Danych:** Pandas, OpenPyXL
* **Tłumaczenie:** Deep-Translator (Google Translate Engine)
* **Parsowanie:** Regex (`re`)

---

## ⚙️ Instalacja i Uruchomienie

1. **Sklonuj repozytorium:**
   ```bash
   git clone [https://github.com/TWOJA-NAZWA/allegro_trend_bot.git](https://github.com/TWOJA-NAZWA/allegro_trend_bot.git)
   cd allegro_trend_bot

   Pamiętaj tylko, aby mieć w tle uruchomioną przeglądarkę z odpowiednią flagą:
    google-chrome --remote-debugging-port=9222 --user-data-dir="/tmp/chrome_scraping_profile"

    source venv/bin/activate

    xdg-open raport_