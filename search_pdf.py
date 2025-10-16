import os
from tkinter import Tk, Label, Entry, Button, Text, Scrollbar, END, Frame
from tkinter.filedialog import askdirectory
from PyPDF2 import PdfReader


def search_text_in_pdf(directory_path, text_to_find):
    """Осуществляет поиск текста в PDF документах."""
    results = []
    for root, _, files in os.walk(directory_path):
        for file_name in files:
            if file_name.lower().endswith('.pdf'):
                full_file_path = os.path.join(root, file_name)
                try:
                    with open(full_file_path, 'rb') as f:
                        reader = PdfReader(f)
                        page_count = len(reader.pages)

                        # Проверяем каждую страницу документа
                        found_on_pages = []
                        for i in range(page_count):
                            content = reader.pages[i].extract_text()
                            if text_to_find in content:
                                found_on_pages.append(i + 1)

                        if found_on_pages:
                            result_message = f'Файл {file_name}: Страницы {found_on_pages}'
                            results.append(result_message)
                except Exception as e:
                    print(f'Ошибка обработки файла {full_file_path}: {e}')

    return '\n'.join(results)


def on_search():
    directory = entry_directory.get()
    text_to_find = entry_text.get()

    if not directory or not text_to_find:
        output.delete('1.0', END)
        output.insert(END, 'Заполните оба поля!')
        return

    result = search_text_in_pdf(directory, text_to_find)
    output.delete('1.0', END)
    output.insert(END, result)


# Интерфейс приложения
root = Tk()
root.title("Поиск текста в PDF")

Label(root, text="Каталог:").grid(row=0, column=0, sticky='w')
entry_directory = Entry(root, width=50)
entry_directory.grid(row=0, column=1, padx=(5, 0))
Button(root, text="Обзор...", command=lambda: entry_directory.insert(0, askdirectory())).grid(row=0, column=2)

Label(root, text="Искомый текст:").grid(row=1, column=0, sticky='w')
entry_text = Entry(root, width=50)
entry_text.grid(row=1, column=1, padx=(5, 0))

search_button = Button(root, text="Искать", command=on_search)
search_button.grid(row=2, columnspan=3, pady=10)

output_frame = Frame(root)
output_frame.grid(row=3, columnspan=3)
scroll_y = Scrollbar(output_frame, orient="vertical")
output = Text(output_frame, height=10, width=60, yscrollcommand=scroll_y.set)
scroll_y.config(command=output.yview)
scroll_y.pack(side="right", fill="y")
output.pack(fill="both", expand=True)

root.mainloop()