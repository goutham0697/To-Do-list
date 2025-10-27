import tkinter as tk
from tkinter import messagebox, simpledialog
import requests

API_BASE = "http://127.0.0.1:8000"

class TodoGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Todo GUI (FastAPI + Tkinter)")
        self.geometry("560x480")
        self.resizable(False, False)

        # Input row
        self.entry = tk.Entry(self, width=45)
        self.entry.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        tk.Button(self, text="Add Task", command=self.add_task).grid(row=0, column=1, padx=10, pady=10)

        # Listbox
        self.listbox = tk.Listbox(self, width=70, height=20, selectmode=tk.SINGLE)
        self.listbox.grid(row=1, column=0, columnspan=2, padx=10)
        scrollbar = tk.Scrollbar(self, command=self.listbox.yview)
        scrollbar.grid(row=1, column=2, sticky="ns")
        self.listbox.config(yscrollcommand=scrollbar.set)

        # Bottom buttons
        btns = tk.Frame(self)
        btns.grid(row=2, column=0, columnspan=2, pady=10, sticky="we")
        tk.Button(btns, text="Toggle Done", command=self.toggle_done).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Edit Title", command=self.edit_title).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Delete Task", command=self.delete_task).grid(row=0, column=2, padx=5)
        tk.Button(btns, text="Refresh", command=self.refresh).grid(row=0, column=3, padx=5)

        self.tasks_cache = []
        self.refresh()

    # -------- Helpers --------
    def api(self, method, path, **kwargs):
        url = f"{API_BASE}{path}"
        resp = requests.request(method, url, timeout=7, **kwargs)
        if not (200 <= resp.status_code < 300):
            raise RuntimeError(f"{resp.status_code} {resp.text}")
        return resp

    def selected_task_id(self):
        idx = self.listbox.curselection()
        if not idx:
            messagebox.showinfo("Info", "Select a task.")
            return None
        return self.tasks_cache[idx[0]]["id"]

    def render(self):
        self.listbox.delete(0, tk.END)
        for t in self.tasks_cache:
            mark = "✅" if t["done"] else "❌"
            self.listbox.insert(tk.END, f'[{t["id"]:03}] {mark} {t["title"]}')

    # -------- Actions --------
    def refresh(self):
        try:
            self.tasks_cache = self.api("GET", "/tasks").json()
            self.render()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load tasks:\n{e}")

    def add_task(self):
        title = self.entry.get().strip()
        if not title:
            messagebox.showwarning("Validation", "Please enter a task.")
            return
        try:
            self.api("POST", "/tasks", json={"title": title})
            self.entry.delete(0, tk.END)
            self.refresh()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add task:\n{e}")

    def toggle_done(self):
        tid = self.selected_task_id()
        if tid is None: return
        task = next((t for t in self.tasks_cache if t["id"] == tid), None)
        if not task: return
        try:
            self.api("PATCH", f"/tasks/{tid}", json={"done": (not task["done"])})
            self.refresh()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update task:\n{e}")

    def edit_title(self):
        tid = self.selected_task_id()
        if tid is None: return
        task = next((t for t in self.tasks_cache if t["id"] == tid), None)
        if not task: return
        new_title = simpledialog.askstring("Edit Title", "New title:", initialvalue=task["title"])
        if new_title is None:  # user cancelled
            return
        new_title = new_title.strip()
        if not new_title:
            messagebox.showwarning("Validation", "Title cannot be empty.")
            return
        try:
            self.api("PATCH", f"/tasks/{tid}", json={"title": new_title})
            self.refresh()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to edit task:\n{e}")

    def delete_task(self):
        tid = self.selected_task_id()
        if tid is None: return
        if not messagebox.askyesno("Confirm", "Delete this task?"): return
        try:
            self.api("DELETE", f"/tasks/{tid}")
            self.refresh()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete task:\n{e}")

if __name__ == "__main__":
    app = TodoGUI()
    app.mainloop()
