from playwright.sync_api import sync_playwright
import random
import time
import re

class TrendScraperService:
    def __init__(self, headless: bool = False):
        pass

    def _human_delay(self, min_ms: int = 1000, max_ms: int = 2500):
        time.sleep(random.randint(min_ms, max_ms) / 1000.0)

    def search_trending_keywords(self, phrase: str, limit: int = 5) -> list:
        results = []
        seen_offers = set()
        
        with sync_playwright() as p:
            print("🔌 Podłączam się do Chrome'a...")
            try:
                browser = p.chromium.connect_over_cdp("http://localhost:9222")
                context = browser.contexts[0]
                page = context.new_page()

                url = f"https://allegro.pl/listing?string={phrase}&order=qd"
                print("🌍 Wchodzę na pierwszą stronę wyników...")
                
                page.goto(url, wait_until="domcontentloaded")
                self._human_delay(2000, 3000)

                try:
                    cookie_btn = page.locator("button[data-role='accept-consent']")
                    if cookie_btn.is_visible():
                        cookie_btn.click()
                        self._human_delay(500, 1500)
                except Exception:
                    pass

                print("📜 Szybkie przewijanie strony...")
                for _ in range(3):
                    page.evaluate("window.scrollBy(0, 800)")
                    self._human_delay(800, 1200)

                mega_selector = "article, [data-role='offer'], [data-box-name*='offerTile'], [data-analytics-view-custom-index]"
                offers = page.locator(mega_selector).all()
                
                if len(offers) == 0:
                    print("⚠️ Brak ofert. Kończę skanowanie.")
                    return []

                print(f"✅ Znaleziono {len(offers)} kafelków. Pobieram i czyszczę dane...")

                for offer in offers:
                    try:
                        full_text = offer.inner_text().replace('\n', ' ')

                        title_loc = offer.locator("h2")
                        if title_loc.count() == 0:
                            title_loc = offer.locator("h3")
                        title = title_loc.first.inner_text() if title_loc.count() > 0 else "Brak nazwy"

                        if title == "Brak nazwy" or not title:
                            continue

                        price_match = re.search(r"([\d\s\xa0]+,\d{2})\s*zł", full_text)
                        price = f"{price_match.group(1).strip()} zł" if price_match else "Brak ceny"

                        # Unikamy duplikatów
                        offer_key = f"{title}_{price}"
                        if offer_key in seen_offers:
                            continue
                        seen_offers.add(offer_key)

                        # --- WYCIĄGANIE OCEN (z atrybutu aria-label) ---
                        rating_loc = offer.locator("div[role='group'][aria-label*='ocen']")
                        if rating_loc.count() > 0:
                            aria_text = rating_loc.first.get_attribute("aria-label") or ""
                            reviews_match = re.search(r"(\d+[\d\s\xa0]*)\s*ocen", aria_text, re.IGNORECASE)
                            if reviews_match:
                                clean_reviews = re.sub(r"[^\d]", "", reviews_match.group(1))
                                reviews_text = f"{clean_reviews} ocen"
                            else:
                                reviews_text = "Brak ocen"
                        else:
                            reviews_text = "Brak ocen"

                        # --- POPULARNOŚĆ ---
                        pop_match = re.search(r"((?:ponad\s)?[\d\s\xa0,]+(?:\s*tys\.)?\+?\s*(?:osób|osoby)?)\s*kup", full_text, re.IGNORECASE)
                        buyers_text = pop_match.group(1).strip() + " kupiło" if pop_match else "Brak danych"

                        raw_number = 0
                        if pop_match:
                            raw_text = pop_match.group(1).lower()
                            if "tys" in raw_text:
                                digits = re.sub(r"[^\d,]", "", raw_text).replace(",", ".")
                                if digits:
                                    raw_number = int(float(digits) * 1000)
                            else:
                                digits = re.sub(r"[^\d]", "", raw_text)
                                if digits:
                                    raw_number = int(digits)

                        results.append({
                            "title": title,
                            "price": price,
                            "popularity": buyers_text,
                            "raw_sales": raw_number,
                            "reviews": reviews_text
                        })

                    except Exception as parse_err:
                        continue
                        
            except Exception as e:
                print(f"Wystąpił błąd silnika przeglądarki: {e}")

            finally:
                if 'page' in locals():
                    page.close()
                
            results.sort(key=lambda x: x["raw_sales"], reverse=True)
            return results[:limit]