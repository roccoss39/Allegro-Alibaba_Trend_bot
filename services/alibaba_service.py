from playwright.sync_api import sync_playwright
import urllib.parse
import random
import time
import re
from deep_translator import GoogleTranslator  # <-- NOWOŚĆ: Nasz tłumacz!

class AlibabaScraperService:
    def __init__(self):
        self.stopwords = [
            "złoty", "czarny", "szary", "różowe", "różowy", "biały", "niebieski", "zielony",
            "damski", "męski", "dziecięcy", "polska", "wersja", "pl", "rozmowy", "menu"
        ]
        # Inicjalizacja tłumacza: z polskiego na angielski
        self.translator = GoogleTranslator(source='pl', target='en')

    def _human_delay(self, min_ms: int = 1500, max_ms: int = 3500):
        time.sleep(random.randint(min_ms, max_ms) / 1000.0)

    def clean_and_translate_title(self, title: str) -> str:
        # 1. Usuwamy polskie kolory i śmieci marketingowe
        words = title.split()
        cleaned_words = [w for w in words if w.lower() not in self.stopwords]
        cleaned_title = " ".join(cleaned_words)
        
        # 2. Tłumaczymy resztę na język angielski
        try:
            translated_title = self.translator.translate(cleaned_title)
            return translated_title
        except Exception as e:
            print(f"⚠️ [TLUMACZ BŁĄD] Nie udało się przetłumaczyć: {e}. Używam oryginału.")
            return cleaned_title

    def search_prices(self, product_name: str) -> list:
        # TŁUMACZENIE W LOCIE
        search_query_en = self.clean_and_translate_title(product_name)
        
        # --- ZMIANA 1: Używamy quote_plus, żeby spacje zamieniały się w '+' (jak w przeglądarce) ---
        encoded_query = urllib.parse.quote_plus(search_query_en)
        
        # LOGIKA WERYFIKACJI KRZYŻOWEJ
        english_words = [w.lower() for w in search_query_en.split() if len(w) > 2]
        valid_words = set(english_words)
        required_matches = min(3, len(valid_words))
        
        # --- ZMIANA 2: Używamy nowego endpointu DEEP SEARCH (ProSearch) ---
        url = f"https://www.alibaba.com/search/page?SearchScene=proSearch&SearchText={encoded_query}&pro=true"
        
        results = []
        
        with sync_playwright() as p:
            print(f"🔌 [ALIBABA] Podłączam się do Chrome'a...")
            try:
                browser = p.chromium.connect_over_cdp("http://localhost:9222")
                context = browser.contexts[0]
                page = context.new_page()
                
                # W terminalu ładnie pokażemy, jak bot przetłumaczył frazę!
                print(f"🌍 [ALIBABA] Szukam przetłumaczonej frazy: '{search_query_en}'...")
                page.goto(url, wait_until="domcontentloaded")
                self._human_delay(2000, 4000)
                
                try:
                    body_text = page.locator("body").inner_text().lower()
                    if "unusual traffic from your network" in body_text or "please slide to verify" in body_text:
                        print("\n🚨 [ALIBABA ALARM] Wykryto suwak zabezpieczający!")
                        print("🤖 [AUTO-SOLVE] Próbuję automatycznie oszukać zabezpieczenie i przesunąć suwak...")
                        
                        # Typowe selektory suwaków na Alibabie (np. id="nc_1_n1z")
                        slider_handle = page.locator("#nc_1_n1z, .btn_slide, .nc_iconfont").first
                        
                        if slider_handle.is_visible(timeout=3000):
                            box = slider_handle.bounding_box()
                            if box:
                                start_x = box["x"] + box["width"] / 2
                                start_y = box["y"] + box["height"] / 2
                                
                                # 1. Ustawienie kursora i kliknięcie
                                page.mouse.move(start_x, start_y)
                                page.mouse.down()
                                
                                # Chwila "zawahania" po wciśnięciu przycisku (100-300 ms)
                                time.sleep(random.uniform(0.1, 0.3))
                                
                                # 2. Symulacja nierównego przeciągania
                                target_x = start_x + 350 # Zakładany dystans
                                current_x = start_x
                                
                                while current_x < target_x:
                                    # Losowy krok w prawo (od 15 do 45 pikseli - szarpnięcia)
                                    step = random.randint(15, 45)
                                    current_x += step
                                    
                                    if current_x > target_x:
                                        current_x = target_x
                                        
                                    # Drżenie ręki w osi Y (lekko w górę i w dół o max 4 piksele)
                                    jitter_y = start_y + random.randint(-4, 4)
                                    
                                    # Wykonanie mikroruchu
                                    page.mouse.move(current_x, jitter_y, steps=random.randint(2, 4))
                                    
                                    # Losowa przerwa między szarpnięciami (od 20 do 90 milisekund)
                                    time.sleep(random.uniform(0.02, 0.09))
                                
                                # 3. Zatrzymanie na końcu przed puszczeniem (częste u ludzi)
                                time.sleep(random.uniform(0.2, 0.5))
                                page.mouse.up()
                                
                                print("✅ [AUTO-SOLVE] Wykonano 'ludzkie' przesunięcie! Czekam na reakcję...")
                                self._human_delay(2000, 4000)
                        else:
                            print("⚠️ [AUTO-SOLVE] Nie znalazłem elementu suwaka na stronie.")
                            
                        # Sprawdzamy, czy auto-solve zadziałał
                        body_text_after = page.locator("body").inner_text().lower()
                        if "unusual traffic from your network" in body_text_after or "please slide to verify" in body_text_after:
                            print("❌ [AUTO-SOLVE] Niestety, Alibaba odrzuciła ruch bota. Włączam Tryb Ręczny na 20 sekund...")
                            for i in range(20, 0, -1):
                                print(f"   Zostało {i} sekund...", end="\r")
                                time.sleep(1)
                            print("\n✅ Czas minął, idę dalej...\n")
                except Exception as e:
                    pass
                # -------------------------------------------------------

                # -------------------------------------------------------

                try:
                    close_btn = page.locator(".close-btn, .ui2-dialog-close").first
                    if close_btn.is_visible():
                        close_btn.click()
                        self._human_delay(1000, 2000)
                except Exception:
                    pass
                
                print("📜 [ALIBABA] Przewijam stronę, by załadować oferty...")
                
                for scroll_step in range(4):
                    try:
                        page.evaluate("window.scrollBy(0, 700)")
                        self._human_delay(1000, 2000)
                    except Exception as e:
                        if "Execution context was destroyed" in str(e) or "Target closed" in str(e):
                            print("\n🚨 [ALIBABA ALARM] Wykryto przeładowanie strony z suwakiem!")
                            print("⏳ BOT ZATRZYMANY: Masz 20 sekund na ręczne przesunięcie suwaka...")
                            for i in range(20, 0, -1):
                                print(f"   Zostało {i} sekund...", end="\r")
                                time.sleep(1)
                            print("\n✅ Czas minął, wznawiam pracę bota...\n")
                            try:
                                page.wait_for_load_state("domcontentloaded", timeout=5000)
                            except:
                                pass

                mega_selector = (
                    ".search-card-item, .list-no-v2-outter, .organic-offer-wrapper, "
                    "[data-content='abox-ProductCard'], .fy23-search-card, .gallery-card, "
                    "[data-spm='product']"
                )
                
                cards = page.locator(mega_selector).all()
                
                if len(cards) == 0:
                    return [], search_query_en
                    
                seen_prices = set()

                for card in cards:
                    if len(results) >= 5:
                        break
                        
                    try:
                        text = card.inner_text().replace('\n', ' ')
                        text_lower = text.lower()
                        
                        # --- ZABEZPIECZENIE: Odrzucamy reklamy (tylko pełne słowa!) ---
                        if re.search(r'\b(sponsored|ad|reklama)\b', text_lower):
                            continue
                        # -------------------------------------------------------------

                        # Weryfikacja wspólnych słów
                        matched_words = [w for w in valid_words if w in text_lower]
                        if len(matched_words) < required_matches:
                            continue 
                            
                        # ==========================================
                        # 🛡️ NOWOŚĆ: FILTR ALFANUMERYCZNY (Oznaczenia Modeli)
                        # ==========================================
                        # Szukamy słów, które zawierają cyfry (np. "g20", "215w", "70mai")
                        model_keywords = [w for w in valid_words if any(char.isdigit() for char in w)]
                        
                        # Jeśli w naszej szukanej frazie jest oznaczenie z cyfrą...
                        if model_keywords:
                            # ...to przynajmniej JEDNO z nich MUSI znaleźć się na kafelku w Chinach!
                            if not any(model_kw in text_lower for model_kw in model_keywords):
                                continue
                        # ==========================================
                        
                        # ==========================================
                        # 🏷️ NOWOŚĆ: WYCIĄGANIE TYTUŁU Z ALIBABY
                        # ==========================================
                        # Szukamy typowych tagów tytułów na Alibabie
                        title_loc = card.locator("h2, h3, h4, .search-card-e-title").first
                        if title_loc.count() > 0:
                            alibaba_title = title_loc.inner_text().replace('\n', ' ').strip()
                        else:
                            # Fallback: Bierzemy pierwsze 8 słów, jeśli nie znaleziono nagłówka
                            alibaba_title = " ".join(text.split()[:8]) + "..."
                        # ==========================================

                        regex_pattern = r"(?:US\s*\$|\$|€|PLN)\s*\d{1,3}(?:[ ,]\d{3})*(?:[.,]\d{1,2})?(?:\s*-\s*(?:US\s*\$|\$|€|PLN)?\s*\d{1,3}(?:[ ,]\d{3})*(?:[.,]\d{1,2})?)?|\d{1,3}(?:[ ,]\d{3})*(?:[.,]\d{1,2})?(?:\s*-\s*\d{1,3}(?:[ ,]\d{3})*(?:[.,]\d{1,2})?)?\s*(?:zł|PLN|EUR|€)"
                        price_match = re.search(regex_pattern, text, re.IGNORECASE)
                        moq_match = re.search(r"(\d+)\s*(?:piece|pieces|set|sets|unit|units|box|boxes|sztuk|sztuki|szt\.?)", text, re.IGNORECASE)
                        
                        if price_match:
                            price = price_match.group(0).strip()
                            moq = f"Min. zamówienie: {moq_match.group(1)} szt." if moq_match else "Min. zamówienie: Brak danych"
                            
                            if price in seen_prices:
                                continue
                            seen_prices.add(price)

                            results.append({
                                "price": price,
                                "moq": moq,
                                "alibaba_title": alibaba_title  # <-- Przekazujemy tytuł dalej
                            })
                    except Exception:
                        continue
                
            except Exception as e:
                print(f"❌ Błąd silnika przeglądarki (Alibaba): {e}")
            finally:
                if 'page' in locals():
                    page.close()
                    
        return results, search_query_en