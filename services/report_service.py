import pandas as pd
from datetime import datetime

class ReportService:
    @staticmethod
    def create_combined_report(allegro_items, all_alibaba_results):
        print("   Zapisuję wszystkie zgromadzone dane do jednego zbiorczego arkusza...")
        
        # 1. Przygotowanie głównej zakładki (Trendy Allegro + Widełki z Chin)
        allegro_df_data = []
        for item in allegro_items:
            alibaba_prices = [offer['price'] for offer in item.get('alibaba_offers', [])]
            price_summary = ", ".join(alibaba_prices[:3]) if alibaba_prices else "Brak danych"
            
            allegro_df_data.append({
                "Kategoria": item.get('phrase', 'INNA').upper(),
                "Tytuł Oferty (Allegro)": item['title'],
                "Cena Polska": item['price'],
                "Liczba Ocen": str(item['reviews']).replace(' ocen', '').strip(),
                "Sprzedane Sztuki": item['raw_sales'],
                # Usunięto kolumnę "Szukana fraza (Chiny)" dla lepszej czytelności!
                "Ceny Hurtowe (Chiny)": price_summary
            })
            
        df_allegro = pd.DataFrame(allegro_df_data)

        # 2. Przygotowanie drugiej zakładki
        df_alibaba = pd.DataFrame(all_alibaba_results)
        
        # Upewniamy się, że kolumna Kategoria jest pierwsza z lewej dla wygody
        if not df_alibaba.empty and "Kategoria" in df_alibaba.columns:
            cols = ["Kategoria"] + [col for col in df_alibaba.columns if col != "Kategoria"]
            df_alibaba = df_alibaba[cols]

        # 3. Zapis do pliku
        date_str = datetime.now().strftime("%Y-%m-%d_%H%M")
        filename = f"zbiorczy_raport_trendow_{date_str}.xlsx"

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df_allegro.to_excel(writer, sheet_name='Porównanie Cenowe', index=False)
            
            if not df_alibaba.empty:
                df_alibaba.to_excel(writer, sheet_name='Szczegóły Ofert (Chiny)', index=False)
            
            # Autodopasowanie szerokości kolumn dla estetyki
            for sheet_name in writer.sheets:
                worksheet = writer.sheets[sheet_name]
                for col in worksheet.columns:
                    max_length = 0
                    column = col[0].column_letter
                    for cell in col:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    worksheet.column_dimensions[column].width = max_length + 3

        return filename