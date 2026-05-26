import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from pypdf import PdfWriter
import os


class PDFMergerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        self.pdf_files = []
        
        # Title
        title_label = tk.Label(
            root, 
            text="PDF Merger", 
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=10)
        
        # Frame for buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10, padx=10, fill="x")
        
        # Add PDF button
        add_btn = tk.Button(
            button_frame, 
            text="Add PDF", 
            command=self.add_pdf,
            bg="#4CAF50",
            fg="white",
            padx=10,
            pady=5
        )
        add_btn.pack(side="left", padx=5)
        
        # Remove PDF button
        remove_btn = tk.Button(
            button_frame, 
            text="Remove Selected", 
            command=self.remove_pdf,
            bg="#ff9800",
            fg="white",
            padx=10,
            pady=5
        )
        remove_btn.pack(side="left", padx=5)
        
        # Clear All button
        clear_btn = tk.Button(
            button_frame, 
            text="Clear All", 
            command=self.clear_all,
            bg="#f44336",
            fg="white",
            padx=10,
            pady=5
        )
        clear_btn.pack(side="left", padx=5)
        
        # Label for file list
        list_label = tk.Label(root, text="Selected PDFs:", font=("Arial", 10, "bold"))
        list_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Listbox to display selected PDFs
        self.file_listbox = tk.Listbox(root, height=10, selectmode="single")
        self.file_listbox.pack(padx=10, pady=5, fill="both", expand=True)
        
        # Frame for merge section
        merge_frame = tk.Frame(root)
        merge_frame.pack(pady=10, padx=10, fill="x")
        
        # Output filename label and entry
        output_label = tk.Label(merge_frame, text="Output Filename:")
        output_label.pack(side="left", padx=5)
        
        self.output_entry = tk.Entry(merge_frame, width=30)
        self.output_entry.insert(0, "merged.pdf")
        self.output_entry.pack(side="left", padx=5)
        
        # Merge button
        merge_btn = tk.Button(
            root, 
            text="Merge PDFs", 
            command=self.merge_pdfs,
            bg="#2196F3",
            fg="white",
            padx=20,
            pady=8,
            font=("Arial", 12, "bold")
        )
        merge_btn.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(
            root, 
            text="Ready", 
            font=("Arial", 9),
            fg="green"
        )
        self.status_label.pack(pady=5)
    
    def add_pdf(self):
        files = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        for file in files:
            if file not in self.pdf_files:
                self.pdf_files.append(file)
        self.update_listbox()
        self.update_status(f"Added {len(files)} file(s)")
    
    def remove_pdf(self):
        selection = self.file_listbox.curselection()
        if selection:
            index = selection[0]
            self.pdf_files.pop(index)
            self.update_listbox()
            self.update_status("File removed")
        else:
            messagebox.showwarning("Warning", "Please select a file to remove")
    
    def clear_all(self):
        if self.pdf_files:
            self.pdf_files.clear()
            self.update_listbox()
            self.update_status("All files cleared")
        else:
            messagebox.showinfo("Info", "No files to clear")
    
    def update_listbox(self):
        self.file_listbox.delete(0, tk.END)
        for idx, file in enumerate(self.pdf_files, 1):
            self.file_listbox.insert(tk.END, f"{idx}. {os.path.basename(file)}")
    
    def update_status(self, message):
        self.status_label.config(text=message, fg="green")
        self.root.after(3000, lambda: self.status_label.config(text="Ready"))
    
    def merge_pdfs(self):
        if not self.pdf_files:
            messagebox.showerror("Error", "Please add at least one PDF file")
            return
        
        output_filename = self.output_entry.get().strip()
        if not output_filename:
            messagebox.showerror("Error", "Please enter an output filename")
            return
        
        if not output_filename.endswith(".pdf"):
            output_filename += ".pdf"
        
        try:
            merger = PdfWriter()
            
            for pdf in self.pdf_files:
                if not os.path.exists(pdf):
                    messagebox.showerror("Error", f"File not found: {pdf}")
                    return
                merger.append(pdf)
            
            merger.write(output_filename)
            messagebox.showinfo("Success", f"PDFs merged successfully!\nOutput: {output_filename}")
            self.update_status("Merge completed successfully")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred:\n{str(e)}")
            self.update_status("Merge failed")


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerGUI(root)
    root.mainloop()