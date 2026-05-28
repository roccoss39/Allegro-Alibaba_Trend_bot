import sys
import time
import random
from services.trend_service import TrendScraperService
from services.alibaba_service import AlibabaScraperService
from services.report_service import ReportService

def main():
    PHRASES = [
        "kamera samochodowa", "szczoteczka soniczna", "odkurzacz pionowy", 
        "projektor rzutnik led", "słuchawki bezprzewodowe tws", "smartwatch damski", 
        "dron z kamerą 4k", "głośnik bluetooth", "nawilżacz powietrza", 
        "oczyszczacz powietrza", "depilator laserowy ipl", "prostownica do włosów", 
        "masażer do karku", "frezarka do paznokci", "wkrętarka akumulatorowa", 
        "kamera obrotowa wifi", "stacja pogodowa", "mop parowy", "robot sprzątający", 
        "hulajnoga elektryczna", "kamera sportowa", "pistolet do masażu", 
        "latarka czołowa led", "słuchawki nauszne z anc", "klawiatura mechaniczna", 
        "myszka bezprzewodowa", "rejestrator jazdy lusterko", "lampa pierścieniowa ring", 
        "alkomat elektrochemiczny", "termometr bezdotykowy"
    ]
    
    LIMIT = 5
    
    trend_bot = TrendScraperService()
    alibaba_bot = AlibabaScraperService()
    report_bot = ReportService()
    
    print("🚀 URUCHAMIAM TRYB NOCNY (MASOWY ZBIÓR DANYCH Z AUTO-ZAPISEM)")
    
    master_allegro_items = []
    master_alibaba_results = []
    
    # Przechowujemy nazwę pliku, żeby ją aktualizować
    current_report_file = None

    try:
        for current_phrase in PHRASES:
            print(f"\n{'='*60}")
            print(f"📦 ANALIZUJĘ KATEGORIĘ: '{current_phrase.upper()}'")
            print(f"{'='*60}\n")
            
            try:
                # 1. Pobieranie danych z Allegro
                trending_items = trend_bot.search_trending_keywords(phrase=current_phrase, limit=LIMIT)
                if not trending_items:
                    print(f"❌ Brak danych na Allegro dla '{current_phrase}'. Pomijam.")
                    continue

                print(f"--- TOP {LIMIT} NA ALLEGRO ---")
                for idx, item in enumerate(trending_items, 1):
                    print(f"{idx}. {item['title']} (Cena: {item['price']}, Sprzedano: {item['raw_sales']} szt.)")

                # 2. Wyszukiwanie na Alibabie
                print(f"\n🇨🇳 SZUKAM CEN W CHINACH...")
                for idx, item in enumerate(trending_items, 1):
                    print(f"➡️ [{idx}/{LIMIT}] Szukam: '{item['title']}'")
                    alibaba_results, used_query = alibaba_bot.search_prices(item['title'])
                    
                    item['alibaba_query'] = used_query
                    item['alibaba_offers'] = alibaba_results
                    item['phrase'] = current_phrase

                    if alibaba_results:
                        print(f"   ✅ [Znaleziono {len(alibaba_results)} ofert]")
                        for res in alibaba_results:
                            master_alibaba_results.append({
                                "Kategoria": current_phrase.upper(),
                                "Produkt Allegro": item['title'],
                                "Szukana Fraza": used_query,
                                "Tytuł z Alibaby": res['alibaba_title'],
                                "Cena Hurtowa": res['price'],
                                "MOQ": res['moq']
                            })
                    else:
                        print(f"   ⚠️ [Brak wyników]")

                # 3. Dodanie do głównej bazy
                master_allegro_items.extend(trending_items)

                # 4. AUTO-ZAPIS PO KAŻDEJ KATEGORII (Zabezpieczenie przed utratą danych)
                print("\n💾 [AUTO-SAVE] Aktualizuję plik Excel z nowymi danymi...")
                current_report_file = report_bot.create_combined_report(
                    allegro_items=master_allegro_items, 
                    all_alibaba_results=master_alibaba_results
                )
                print(f"✅ Zapisano stan w pliku: {current_report_file}")

                # 5. Odpoczynek dla serwerów Alibaby (od 60 do 90 sekund)
                if current_phrase != PHRASES[-1]:
                    delay = random.randint(60, 90)
                    print(f"\n⏳ Zarządzam przerwę nocną na {delay} sekund, aby uniknąć bana IP...")
                    for i in range(delay, 0, -1):
                        print(f"   Zostało {i} sekund...", end="\r")
                        time.sleep(1)
                    print("\n")

            except Exception as e:
                print(f"❌ Błąd podczas analizy '{current_phrase}': {e}. Przechodzę do następnej.")
                continue

    except KeyboardInterrupt:
        print("\n🛑 RĘCZNE ZATRZYMANIE BOTA!")
    except Exception as e:
        print(f"\n❌ WYSTĄPIŁ BŁĄD KRYTYCZNY ZATRZYMUJĄCY PĘTLĘ: {e}")
    finally:
        print("\n" + "="*60)
        print("📊 PODSUMOWANIE NOCNEJ ZMIANY")
        print("="*60)
        if current_report_file:
            print(f"✅ Ostatni pomyślny zapis danych znajduje się w pliku: {current_report_file}")
            print(f"📦 Przeanalizowano łącznie ofert z Allegro: {len(master_allegro_items)}")
            print(f"🇨🇳 Znaleziono łącznie weryfikowalnych ofert w Chinach: {len(master_alibaba_results)}")
        else:
            print("❌ Bot nie zdążył zebrać i zapisać żadnych danych.")
        
        print("\n🎉 DOBRANOC I OWOCOWEJ ANALIZY RANO!")

if __name__ == "__main__":
    main()