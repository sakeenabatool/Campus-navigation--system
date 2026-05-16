import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from graph import create_sample_campus
from astar import astar_search
import json

class CampusNavigationGUI:
    def __init__(self, master):
        self.master = master
        master.title("Campus Navigation System")
        master.geometry("800x650")
        
        self.graph = None
        self.locations = []
        self.node_coords = {}
        
        # Create menu bar
        self.create_menu()
        
        # Create status bar
        self.status_bar = tk.Label(master, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create main container
        self.main_container = tk.Frame(master)
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Create pages
        self.menu_page = tk.Frame(self.main_container, bg="#ECF0F1")
        self.graph_page = tk.Frame(self.main_container, bg="#ECF0F1")
        
        # Setup each page
        self.setup_menu_page()
        self.setup_graph_page()
        
        # Show menu page first
        self.show_menu()
    
    def show_menu(self):
        """Show menu page, hide graph page"""
        self.graph_page.pack_forget()
        self.menu_page.pack(fill=tk.BOTH, expand=True)
    
    def show_graph(self):
        """Show graph page, hide menu page"""
        self.menu_page.pack_forget()
        self.graph_page.pack(fill=tk.BOTH, expand=True)
    
    def setup_menu_page(self):
        """Create menu page with instructions - NO BUTTONS, press Enter to continue"""
        
        # TOP TITLE SECTION
        title_frame = tk.Frame(self.menu_page, bg="#2C3E50", height=120)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        tk.Label(
            title_frame, 
            text="CAMPUS NAVIGATION SYSTEM", 
            font=("Helvetica", 28, "bold"),
            fg="white",
            bg="#2C3E50"
        ).pack(pady=20)
        
        tk.Label(
            title_frame,
            text="A* Pathfinding Algorithm",
            font=("Helvetica", 14),
            fg="#ECF0F1",
            bg="#2C3E50"
        ).pack()
        
        # INSTRUCTIONS SECTION
        content_frame = tk.Frame(self.menu_page, bg="#ECF0F1")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=20)
        
        instructions_frame = tk.LabelFrame(
            content_frame, 
            text="INSTRUCTIONS", 
            font=("Helvetica", 16, "bold"),
            bg="#ECF0F1",
            fg="#2C3E50",
            padx=25,
            pady=20
        )
        instructions_frame.pack(fill=tk.BOTH, expand=True)
        
        instructions_text = """
        1. SELECT START LOCATION
           Choose your starting point from the dropdown menu
        
        2. SELECT DESTINATION
           Choose where you want to go
        
        3. RUN NAVIGATION
           Click the 'Run Navigation' button to find optimal path
        
        4. VIEW RESULTS
           - Optimal path shown in RED on the map
           - Path details displayed in results panel
           - Total travel cost and nodes explored shown
        
        DEMO MODE
           Click 'Demo Mode' for a quick example
        
        KEYBOARD SHORTCUTS
           Ctrl+O - Load map from JSON file
           Ctrl+S - Save path to text file
           Ctrl+C - Clear path from canvas
        
        ABOUT THE ALGORITHM
           This system uses the A* (A-Star) search algorithm with
           Euclidean distance heuristic to find the optimal path
           between campus locations.
        """
        
        tk.Label(
            instructions_frame,
            text=instructions_text,
            font=("Consolas", 11),
            bg="#ECF0F1",
            fg="#2C3E50",
            justify=tk.LEFT
        ).pack(anchor=tk.W)
        
        # ENTER KEY MESSAGE
        enter_frame = tk.Frame(content_frame, bg="#ECF0F1", height=60)
        enter_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)
        enter_frame.pack_propagate(False)
        
        tk.Label(
            enter_frame,
            text="⚠️ BUTTONS ARE NOT WORKING - PRESS ENTER TO CONTINUE ⚠️",
            font=("Helvetica", 12, "bold"),
            fg="red",
            bg="#ECF0F1"
        ).pack()
        
        tk.Label(
            enter_frame,
            text="Press ENTER key to go to Navigation Page",
            font=("Helvetica", 11),
            fg="#2C3E50",
            bg="#ECF0F1"
        ).pack()
        
        # BIND ENTER KEY TO GO TO GRAPH PAGE
        self.menu_page.bind("<Return>", lambda e: self.start_navigation())
        self.master.bind("<Return>", lambda e: self.start_navigation())
        
        # Footer
        footer_frame = tk.Frame(self.menu_page, bg="#2C3E50", height=40)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        footer_frame.pack_propagate(False)
        
        tk.Label(
            footer_frame,
            text="AI2002: Artificial Intelligence | Assignment 3",
            font=("Helvetica", 9),
            fg="#ECF0F1",
            bg="#2C3E50"
        ).pack(pady=10)
    
    def setup_graph_page(self):
        """Create main navigation page with working buttons"""
        
        # Top control panel
        control_panel = tk.Frame(self.graph_page, bg="#34495E", height=110)
        control_panel.pack(fill=tk.X, side=tk.TOP)
        control_panel.pack_propagate(False)
        
        tk.Label(
            control_panel,
            text="CAMPUS NAVIGATION",
            font=("Helvetica", 16, "bold"),
            fg="white",
            bg="#34495E"
        ).pack(pady=5)
        
        # Input row
        input_row = tk.Frame(control_panel, bg="#34495E")
        input_row.pack(pady=5)
        
        tk.Label(input_row, text="Start:", font=("Helvetica", 10, "bold"), fg="white", bg="#34495E").pack(side=tk.LEFT, padx=5)
        self.start_var = tk.StringVar()
        self.start_menu = ttk.Combobox(input_row, textvariable=self.start_var, values=[], state="readonly", width=15)
        self.start_menu.pack(side=tk.LEFT, padx=5)
        
        tk.Label(input_row, text="→", font=("Helvetica", 12, "bold"), fg="white", bg="#34495E").pack(side=tk.LEFT, padx=5)
        
        tk.Label(input_row, text="Destination:", font=("Helvetica", 10, "bold"), fg="white", bg="#34495E").pack(side=tk.LEFT, padx=5)
        self.dest_var = tk.StringVar()
        self.dest_menu = ttk.Combobox(input_row, textvariable=self.dest_var, values=[], state="readonly", width=15)
        self.dest_menu.pack(side=tk.LEFT, padx=5)
        
        # Button row - THESE BUTTONS WORK
        button_row = tk.Frame(control_panel, bg="#34495E")
        button_row.pack(pady=5)
        
        self.run_btn = tk.Button(
            button_row, text="RUN NAVIGATION", bg="#27AE60", fg="white",
            font=("Helvetica", 10, "bold"), padx=10, command=self.run_navigation
        )
        self.run_btn.pack(side=tk.LEFT, padx=5)
        
        self.demo_btn = tk.Button(
            button_row, text="DEMO MODE", bg="#E67E22", fg="white",
            font=("Helvetica", 10, "bold"), padx=10, command=self.demo_mode
        )
        self.demo_btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_btn = tk.Button(
            button_row, text="CLEAR PATH", bg="#E74C3C", fg="white",
            font=("Helvetica", 10, "bold"), padx=10, command=self.clear_path
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        
        self.back_btn = tk.Button(
            button_row, text="BACK TO MENU", bg="#95A5A6", fg="white",
            font=("Helvetica", 10, "bold"), padx=10, command=self.show_menu
        )
        self.back_btn.pack(side=tk.LEFT, padx=5)
        
        # Canvas frame
        canvas_frame = tk.LabelFrame(self.graph_page, text="Campus Map", font=("Helvetica", 10, "bold"))
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.canvas = tk.Canvas(canvas_frame, width=700, height=350, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Output frame
        output_frame = tk.LabelFrame(self.graph_page, text="Results", font=("Helvetica", 10, "bold"))
        output_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.output_text = tk.Text(output_frame, height=6, wrap=tk.WORD)
        self.output_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(self.output_text)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.output_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.output_text.yview)
    
    def start_navigation(self):
        """Initialize graph and switch to graph page"""
        self.graph = create_sample_campus()
        self.locations = list(self.graph.nodes.keys())
        self.start_menu['values'] = self.locations
        self.dest_menu['values'] = self.locations
        if self.locations:
            self.start_var.set(self.locations[0])
            self.dest_var.set(self.locations[0])
        self.draw_graph()
        self.show_graph()
        self.status_bar.config(text="Ready to navigate")
    
    def load_map_from_menu(self):
        """Load custom map from JSON file"""
        file_path = filedialog.askopenfilename(
            title="Load Map",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                from graph import Graph
                self.graph = Graph()
                for node in data['nodes']:
                    self.graph.add_node(node['name'], node['x'], node['y'])
                for edge in data['edges']:
                    self.graph.add_edge(edge['from'], edge['to'], edge['cost'])
                self.locations = list(self.graph.nodes.keys())
                self.start_menu['values'] = self.locations
                self.dest_menu['values'] = self.locations
                if self.locations:
                    self.start_var.set(self.locations[0])
                    self.dest_var.set(self.locations[0])
                self.draw_graph()
                self.show_graph()
                self.status_bar.config(text=f"Loaded: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load map: {e}")
    
    def draw_graph(self):
        """Draw campus map on canvas"""
        if not self.graph:
            return
        
        self.canvas.delete("all")
        self.node_coords = {}
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1:
            canvas_width = 700
        if canvas_height <= 1:
            canvas_height = 350
            
        margin_x = 50
        margin_y = 50

        x_values = [n.x for n in self.graph.nodes.values()]
        y_values = [n.y for n in self.graph.nodes.values()]

        if not x_values or not y_values:
            return

        scale_x = (canvas_width - 2*margin_x) / (max(x_values) - min(x_values))
        scale_y = (canvas_height - 2*margin_y) / (max(y_values) - min(y_values))

        # Draw edges
        for from_node, neighbors in self.graph.edges.items():
            node_from = self.graph.nodes[from_node]
            x1 = (node_from.x - min(x_values)) * scale_x + margin_x
            y1 = canvas_height - ((node_from.y - min(y_values)) * scale_y + margin_y)
            self.node_coords[from_node] = (x1, y1)
            for to_node, cost in neighbors:
                node_to = self.graph.nodes[to_node]
                x2 = (node_to.x - min(x_values)) * scale_x + margin_x
                y2 = canvas_height - ((node_to.y - min(y_values)) * scale_y + margin_y)
                self.canvas.create_line(x1, y1, x2, y2, fill="#BDC3C7", width=2)
                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2
                self.canvas.create_text(mid_x, mid_y, text=str(cost), fill="#7F8C8D", font=("Arial", 8))

        # Draw nodes
        for name, (x, y) in self.node_coords.items():
            self.canvas.create_oval(x-12, y-12, x+12, y+12, fill="#3498DB", outline="#2C3E50", width=2)
            self.canvas.create_text(x, y-18, text=name, font=("Arial", 8, "bold"), fill="#2C3E50")
    
    def highlight_path(self, path):
        """Draw the optimal path in red"""
        if not path:
            return
        for i in range(len(path)-1):
            if path[i] in self.node_coords and path[i+1] in self.node_coords:
                x1, y1 = self.node_coords[path[i]]
                x2, y2 = self.node_coords[path[i+1]]
                self.canvas.create_line(x1, y1, x2, y2, fill="#E74C3C", width=4)

    def run_navigation(self):
        if not self.graph:
            messagebox.showwarning("Warning", "No map loaded. Please start navigation first.")
            return
        
        self.status_bar.config(text="Running navigation...")
        self.canvas.delete("all")
        self.draw_graph()
        start = self.start_var.get()
        destination = self.dest_var.get()
        
        if not start or not destination:
            messagebox.showwarning("Invalid Input", "Please select start and destination!")
            self.status_bar.config(text="Ready")
            return
            
        if start == destination:
            messagebox.showwarning("Invalid Input", "Start and destination cannot be the same!")
            self.status_bar.config(text="Ready")
            return
            
        path, cost, explored = astar_search(self.graph, start, destination)
        self.display_result(path, cost, explored)
        
        if path:
            self.highlight_path(path)
            self.status_bar.config(text=f"Path found! Cost: {cost}, Explored: {explored}")
        else:
            self.status_bar.config(text="No path found")
    
    def demo_mode(self):
        if not self.graph:
            messagebox.showwarning("Warning", "No map loaded. Please start navigation first.")
            return
            
        self.status_bar.config(text="Running demo mode...")
        self.canvas.delete("all")
        self.draw_graph()
        path, cost, explored = astar_search(self.graph, "Main Gate", "Auditorium")
        self.display_result(path, cost, explored)
        if path:
            self.highlight_path(path)
            self.status_bar.config(text=f"Demo: Main Gate to Auditorium | Cost: {cost}")

    def display_result(self, path, cost, explored):
        self.output_text.delete("1.0", tk.END)
        if path:
            self.output_text.insert(tk.END, "=" * 50 + "\n")
            self.output_text.insert(tk.END, f"OPTIMAL PATH:\n")
            self.output_text.insert(tk.END, f"   { ' → '.join(path) }\n\n")
            self.output_text.insert(tk.END, f"TOTAL TRAVEL COST: {cost}\n")
            self.output_text.insert(tk.END, f"PLACES EXPLORED: {explored}\n")
            self.output_text.insert(tk.END, "=" * 50 + "\n")
        else:
            self.output_text.insert(tk.END, "No path found between selected locations.\n")

    def clear_path(self):
        if not self.graph:
            return
        self.canvas.delete("all")
        self.draw_graph()
        self.output_text.delete("1.0", tk.END)
        self.status_bar.config(text="Path cleared")

    def create_menu(self):
        menubar = tk.Menu(self.master)
        self.master.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Load Map", command=self.load_map_from_menu, accelerator="Ctrl+O")
        file_menu.add_command(label="Save Path", command=self.save_path, accelerator="Ctrl+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.master.quit, accelerator="Ctrl+Q")
        
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Reset View", command=self.draw_graph)
        view_menu.add_command(label="Clear Path", command=self.clear_path, accelerator="Ctrl+C")
        
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        help_menu.add_command(label="About", command=self.show_about)
        
        self.master.bind_all("<Control-o>", lambda e: self.load_map_from_menu())
        self.master.bind_all("<Control-s>", lambda e: self.save_path())
        self.master.bind_all("<Control-c>", lambda e: self.clear_path())
        self.master.bind_all("<Control-q>", lambda e: self.master.quit())

    def save_path(self):
        output_text = self.output_text.get("1.0", tk.END).strip()
        if not output_text or "No path found" in output_text:
            messagebox.showwarning("Warning", "No path to save. Run navigation first.")
            return
        file_path = filedialog.asksaveasfilename(
            title="Save Path",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        if file_path:
            with open(file_path, 'w') as f:
                f.write(output_text)
            self.status_bar.config(text=f"Saved to: {file_path}")

    def show_instructions(self):
        messagebox.showinfo("Instructions", "Press ENTER on menu page to start. Then select locations and click RUN NAVIGATION.")

    def show_about(self):
        messagebox.showinfo("About", "Campus Navigation System\nA* Algorithm\nAI2002 Assignment 3")

if __name__ == "__main__":
    root = tk.Tk()
    app = CampusNavigationGUI(root)
    root.mainloop()