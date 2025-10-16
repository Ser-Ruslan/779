import tkinter as tk
from tkinter import ttk, messagebox
from skyrim_builder_extended import SkyrimBuildBuilder
from skyrim_texts_extended import SkyrimTextResources

class SkyrimBuildCreator:
    def __init__(self, root):
        self.root = root
        self.root.title("Экспертная система выбора билда для Скайрима")
        self.root.geometry("560x410")
        
        self.builder = SkyrimBuildBuilder()
        self.texts = SkyrimTextResources()
        self.current_question = 0
        self.answers = {
            'combat_style': '',
            'magic_usage': '',
            'playstyle': '',
            'character_focus': '',
            'summoning': '',
            'armor': ''
        }
        
        self.setup_ui()
        self.show_question(0)
        
    def setup_ui(self):
        # Основной фрейм с прокруткой
        self.main_frame = ttk.Frame(self.root, padding="10")
        self.main_frame.grid(row=0, column=0, sticky="nsew")
        
        # Заголовок
        self.title_label = ttk.Label(self.main_frame, text=self.texts.get_title(), 
                                    font=("Arial", 16, "bold"))
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Прогресс
        self.progress_label = ttk.Label(self.main_frame, text="", font=("Arial", 10))
        self.progress_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))
        
        # Область для вопроса
        self.question_label = ttk.Label(self.main_frame, text="", wraplength=800, 
                                       font=("Arial", 11))
        self.question_label.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(0, 20))
        
        # Фрейм для вариантов ответа с прокруткой
        self.answers_canvas = tk.Canvas(self.main_frame, height=200)
        self.scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", 
                                      command=self.answers_canvas.yview)
        self.answers_frame = ttk.Frame(self.answers_canvas)
        
        self.answers_frame.bind(
            "<Configure>",
            lambda e: self.answers_canvas.configure(
                scrollregion=self.answers_canvas.bbox("all")
            )
        )
        
        self.answers_canvas.create_window((0, 0), window=self.answers_frame, anchor="nw")
        self.answers_canvas.configure(yscrollcommand=self.scrollbar.set)
        
        self.answers_canvas.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=(0, 30))
        self.scrollbar.grid(row=3, column=2, sticky="ns")
        
        # Переменная для хранения выбранного ответа
        self.answer_var = tk.StringVar()
        
        # Фрейм для кнопок навигации
        self.nav_frame = ttk.Frame(self.main_frame)
        self.nav_frame.grid(row=4, column=0, columnspan=2, pady=20)
        
        # Кнопка "Назад"
        self.back_btn = ttk.Button(self.nav_frame, text="Назад", 
                                  command=self.previous_question,
                                  state="disabled")
        self.back_btn.grid(row=0, column=0, padx=10)
        
        # Кнопка "Далее"
        self.next_btn = ttk.Button(self.nav_frame, text="Далее", 
                                  command=self.next_question)
        self.next_btn.grid(row=0, column=1, padx=10)
        
        # Кнопка создания билда
        self.create_btn = ttk.Button(self.nav_frame, text="Создать билд", 
                                    command=self.create_build)
        
        # Область для вывода результата
        self.result_text = tk.Text(self.main_frame, height=20, width=80, wrap=tk.WORD,
                                  font=("Arial", 10))
        self.result_text.grid(row=5, column=0, columnspan=2, pady=10)
        self.result_text.grid_remove()
        
        # Полосы прокрутки для результата
        result_scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", 
                                        command=self.result_text.yview)
        result_scrollbar.grid(row=5, column=2, sticky="ns")
        self.result_text.configure(yscrollcommand=result_scrollbar.set)
        
        # Настройка весов для растягивания
        self.main_frame.columnconfigure(0, weight=1)
        self.main_frame.rowconfigure(3, weight=1)
    
    def show_question(self, question_index):
        self.current_question = question_index
        self.clear_answers_frame()
        
        total_questions = 6
        self.progress_label.config(text=f"Вопрос {question_index + 1} из {total_questions}")
        
        questions = [
            self.show_question1,
            self.show_question2, 
            self.show_question3,
            self.show_question4,
            self.show_question5,
            self.show_question6
        ]
        
        if question_index < len(questions):
            questions[question_index]()
        
        self.update_navigation_buttons()
        self.restore_previous_answer()
    
    def show_question1(self):
        self.question_label.config(text=self.texts.get_question1())
        self.create_radio_buttons(self.texts.get_combat_options())
    
    def show_question2(self):
        self.question_label.config(text=self.texts.get_question2())
        self.create_radio_buttons(self.texts.get_magic_options())
    
    def show_question3(self):
        self.question_label.config(text=self.texts.get_question3())
        self.create_radio_buttons(self.texts.get_playstyle_options())
    
    def show_question4(self):
        self.question_label.config(text=self.texts.get_question4())
        self.create_radio_buttons(self.texts.get_focus_options())
    
    def show_question5(self):
        self.question_label.config(text=self.texts.get_question5())
        self.create_radio_buttons(self.texts.get_summoning_options())
    
    def show_question6(self):
        self.question_label.config(text=self.texts.get_question6())
        self.create_radio_buttons(self.texts.get_armor_options())
    
    def create_radio_buttons(self, options):
        for i, option in enumerate(options):
            rb = ttk.Radiobutton(self.answers_frame, text=option, variable=self.answer_var, 
                                value=option, command=self.on_answer_selected)
            rb.grid(row=i, column=0, sticky=tk.W, pady=5)
    
    def clear_answers_frame(self):
        for widget in self.answers_frame.winfo_children():
            widget.destroy()
    
    def restore_previous_answer(self):
        answer_keys = ['combat_style', 'magic_usage', 'playstyle', 'character_focus', 'summoning', 'armor']
        if self.current_question < len(answer_keys):
            current_key = answer_keys[self.current_question]
            if self.answers[current_key]:
                self.answer_var.set(self.answers[current_key])
            else:
                self.answer_var.set('')
    
    def on_answer_selected(self):
        self.next_btn.config(state="normal")
    
    def update_navigation_buttons(self):
        # Кнопка "Назад"
        self.back_btn.config(state="normal" if self.current_question > 0 else "disabled")
        
        # Кнопки "Далее" и "Создать"
        if self.current_question < 5:
            self.next_btn.grid()
            self.create_btn.grid_remove()
            self.next_btn.config(state="normal" if self.answer_var.get() else "disabled")
        else:
            self.next_btn.grid_remove()
            self.create_btn.grid(row=0, column=1, padx=10)
            self.create_btn.config(state="normal" if self.answer_var.get() else "disabled")
    
    def save_current_answer(self):
        answer_keys = ['combat_style', 'magic_usage', 'playstyle', 'character_focus', 'summoning', 'armor']
        if self.current_question < len(answer_keys):
            current_key = answer_keys[self.current_question]
            self.answers[current_key] = self.answer_var.get()
    
    def next_question(self):
        if self.answer_var.get():
            self.save_current_answer()
            if self.current_question < 5:
                self.show_question(self.current_question + 1)
    
    def previous_question(self):
        if self.current_question > 0:
            self.save_current_answer()
            self.show_question(self.current_question - 1)
    
    def create_build(self):
        if not self.answer_var.get():
            messagebox.showwarning("Предупреждение", "Пожалуйста, выберите ответ!")
            return
        
        self.save_current_answer()
        
        if not all(self.answers.values()):
            messagebox.showwarning("Предупреждение", "Пожалуйста, ответьте на все вопросы!")
            for i, answer in enumerate(self.answers.values()):
                if not answer:
                    self.show_question(i)
                    break
            return
        
        build = self.builder.build_character(self.answers)
        self.display_build(build)
    
    def display_build(self, build):
        self.progress_label.grid_remove()
        self.question_label.grid_remove()
        self.answers_canvas.grid_remove()
        self.scrollbar.grid_remove()
        self.nav_frame.grid_remove()
        
        self.result_text.grid()
        self.result_text.delete(1.0, tk.END)
        
        result = f"=== ВАШ БИЛД ДЛЯ СКАЙРИМА ===\n\n"
        result += f"🎯 Тип билда: {build['build_type']}\n"
        result += f"⚔️ Основное оружие: {build['primary_weapon']}\n"
        result += f"🛡️ Броня: {build['armor_type']}\n\n"
        result += f"📖 Описание:\n{build['description']}\n\n"
        result += f"🎓 Ключевые навыки (макс. уровень):\n{build['key_skills']}\n\n"
        result += f"📈 Рекомендации по развитию:\n{build['development']}\n\n"
        result += f"✅ Сильные стороны:\n{build['strengths']}\n\n"
        result += f"❌ Слабые стороны:\n{build['weaknesses']}\n\n"
        
        self.result_text.insert(1.0, result)

def main():
    root = tk.Tk()
    app = SkyrimBuildCreator(root)
    root.mainloop()

if __name__ == "__main__":
    main()