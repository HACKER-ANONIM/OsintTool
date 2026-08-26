import customtkinter as ctk
import threading
from tkinter import filedialog
from ddgs import DDGS
import webbrowser
import time

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("green")

class DeepAceGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        

       

        self.title("Deep Ace — OSINT Tool")
        self.geometry("800x600")

        # Вкладки
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(fill="both", expand=True, padx=10, pady=10)

        tab_search = self.tabview.add("Search (Deep Ace)")
        tab_meta = self.tabview.add("Meta (Meta Ace)")
        #КНОПКА НОВОСТЕЙ
        self.btn_news = ctk.CTkButton(tab_search, text="📰 Новости", command=self.open_news, fg_color="green", hover_color="dark green")
        self.btn_news.pack(side="left", pady=10)

        # --- Search Tab ---
        ctk.CTkLabel(tab_search, text="Запрос:", font=("Consolas", 14)).pack(anchor="w", padx=10, pady=(10, 5))
        self.entry_query = ctk.CTkEntry(tab_search, width=600, placeholder_text="например: doсker,tor или ютуб")
        self.entry_query.pack(padx=10, pady=5)

        ctk.CTkLabel(tab_search, text="Стартовые страницы (через запятую):", font=("Consolas", 12)).pack(anchor="w", padx=10, pady=(10, 5))
        self.entry_start = ctk.CTkTextbox(tab_search, height=80)
        self.entry_start.insert("1.0", "https://duckduckgo.com")
        self.entry_start.pack(padx=10, pady=5, fill="x")

        self.btn_search = ctk.CTkButton(tab_search, text="🔍 Найти ", command=self.run_search)
        self.btn_search.pack(pady=10)

        self.txt_search_result = ctk.CTkTextbox(tab_search, height=200)
        self.txt_search_result.pack(padx=10, pady=5, fill="both", expand=True)

        self.btn_copy_all = ctk.CTkButton(tab_search, text="📋 Копировать весь текст", command=self.copy_all_text)  
        self.btn_copy_all.pack(pady=(0, 5))

        self.btn_copy_link = ctk.CTkButton(tab_search, text="🔗 Копировать ссылку", command=self.copy_last_link)
        self.btn_copy_link.pack(pady=(0, 10))

        # Это чтобы Ctrl+C работал
        self.txt_search_result.bind("<Control-c>", lambda e: self.copy_all_text())
    def copy_last_link(self):
        # Берем весь текст, разбиваем его на строки
        text = self.txt_search_result.get("0.0", "end")
        lines = text.split("\n")
        link = ""
        
        # Идем с конца (последняя ссылка), ищем строчку с эмодзи 🔗
        for line in reversed(lines):
            if "🔗" in line:
                # Убираем эмодзи и лишние пробелы, оставляем чистый URL
                link = line.replace("🔗", "").strip()
                break
                
        if link:
            self.clipboard_clear()     
            self.clipboard_append(link)    
    def copy_last_link(self):
        # Берем весь текст, разбиваем его на строки
        text = self.txt_search_result.get("0.0", "end")
        lines = text.split("\n")
        link = ""
        
        # Идем с конца (последняя ссылка), ищем строчку с эмодзи 🔗
        for line in reversed(lines):
            if "🔗" in line:
                # Убираем эмодзи и лишние пробелы, оставляем чистый URL
                link = line.replace("🔗", "").strip()
                break
                
        if link:
            self.clipboard_clear()
            self.clipboard_append(link)
        # --- Meta Tab ---
        ctk.CTkLabel(tab_meta, text="Выберите картинку для извлечения метаданных:", font=("Consolas", 14)).pack(anchor="w", padx=10, pady=(10, 5))
        self.btn_select_file = ctk.CTkButton(tab_meta, text="📁 Выбрать файл", command=self.select_and_extract_meta)
        self.btn_select_file.pack(pady=10)

        self.txt_meta_result = ctk.CTkTextbox(tab_meta, height=300)
        self.txt_meta_result.pack(padx=10, pady=5, fill="both", expand=True)
        #---NUWSE TAB---
               # Кнопка поиска
        

    def select_and_extract_meta(self):
        file_path = filedialog.askopenfilename(
            title="Выберите изображение",
            filetypes=[("Изображения", "*.jpg *.jpeg *.png *.gif"), ("Все файлы", "*.*")]
        )
        if not file_path:
            return

        self.txt_meta_result.delete("0.0", "end")
        self.txt_meta_result.insert("0.0", f"🖼 Выбран файл: {file_path}\n")
        self.txt_meta_result.insert("end", "⚠️ Извлечение метаданных пока не реализовано.\n")
        self.txt_meta_result.insert("end", "💡 Можешь добавить сюда код через PIL или exifread.\n")

    def run_search(self):
        """Запускает поиск в отдельном потоке, чтобы окно не висло"""
        query = self.entry_query.get() #
        if not query:
            self.txt_search_result.delete("0.0", "end")
            self.txt_search_result.insert("0.0", "⚠️ Введите запрос для поиска!")
            return
         

        url = f"https://bing.com/?q={query}" 
        webbrowser.open(url)
        # Показываем статус
        self.txt_search_result.delete("0.0", "end")
        self.txt_search_result.insert("0.0", f"🔍 Ищем: '{query}'\n")
        self.txt_search_result.insert("end", "⏳ Подождите, идёт запрос к DuckDuckGo...\n")
        
        # Запускаем фоновый поток
        thread = threading.Thread(target=self._perform_search, args=(query,), daemon=True)
        thread.start()
    # ============ nuwes_surce ================5
    def open_news(self):
        query = self.entry_query.get()
        if not query:
            query = "новости"

        # Запускаем поиск в фоне, чтобы окно не зависло
        threading.Thread(target=self._perform_news_search, args=(query,), daemon=True).start()

    # Это фоновая работа (можно трогать всё, кроме GUI)
    def _perform_news_search(self, query):
        try:
            # Без прокси. С нормальным таймаутом.
            with DDGS(timeout=30) as ddgs:
                results = list(ddgs.news(query, max_results=5))

            # Передаем данные в главный поток
            self.after(0, lambda: self._display_news_results(results))

        except Exception as e:
            # Добавим вызов обработки ошибки, если что-то пойдет не так
            self.after(0, lambda: self._show_error(f"Ошибка поиска: {e}"))

    # Это работа в главном потоке (можно трогать GUI)
    def _display_news_results(self, results):
        self.txt_search_result.delete("0.0", "end")
        self.txt_search_result.insert("0.0", "📰 Свежие новости:\n\n")

        if not results:
            self.txt_search_result.insert("end", "Ничего не найдено.\n")
            return

        for res in results:
            # Безопасно получаем заголовок и ссылку (используем 'url' вместо 'href')
            title = res.get('title', 'Без названия')
            url = res.get('url', 'Ссылка отсутствует') 
            
            self.txt_search_result.insert("end", f"🔹 {title}\n")
            self.txt_search_result.insert("end", f"   🔗 {url}\n\n")



    # ===== ЭТИ МЕТОДЫ ТЕПЕРЬ ВНУТРИ КЛАССА (с отступом в 4 пробела) =====
    def _perform_search(self, query):

        """Выполняет поиск через DuckDuckGo (работает в фоне)"""
        try:
            results = []
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=10):
                    results.append({
                        'title': r.get('title', 'Без заголовка'),
                        'link': r.get('href', '#'),
                        'snippet': r.get('body', 'Описание отсутствует')
                    })
            # Обновляем интерфейс через after (главный поток)
            self.after(0, lambda: self._display_results(results, query))
        except Exception as e:
            error_msg = f"Ошибка при поиске: {e}"
            self.after(0, lambda: self._show_error(error_msg))

    def _display_results(self, results, query):
        """Показывает результаты в текстовом поле (выполняется в главном потоке)"""
        self.txt_search_result.delete("0.0", "end")
        self.txt_search_result.insert("0.0", f"🔍 Ищем: '{query}'\n")
        self.txt_search_result.insert("end", f"✅ Найдено записей: {len(results)}\n\n")

        if not results:
            self.txt_search_result.insert("end", "😕 Ничего не найдено.\n")
            return

        for idx, res in enumerate(results, 1):
            self.txt_search_result.insert("end", f"{idx}. {res['title']}\n")
            self.txt_search_result.insert("end", f"   🔗 {res['link']}\n")
            self.txt_search_result.insert("end", f"   📝 {res['snippet'][:200]}...\n")
            self.txt_search_result.insert("end", "-" * 40 + "\n")

    def _show_error(self, msg):
        self.txt_search_result.delete("0.0", "end")
        self.txt_search_result.insert("0.0", f"❌ {msg}\n")


    def copy_all_text(self):    # отступ 4 пробела
        text = self.txt_search_result.get("0.0", "end")
        self.clipboard_clear()
        self.clipboard_append(text)

    def copy_last_link(self):   # отступ 4 пробела
        text = self.txt_search_result.get("0.0", "end")
        lines = text.split("\n")
        link = ""
        for line in reversed(lines):
            if "🔗" in line:
                link = line.replace("🔗", "").strip()
                break
        if link:
            self.clipboard_clear()
            self.clipboard_append(link)


if __name__ == "__main__":
    app = DeepAceGUI()
    app.mainloop()