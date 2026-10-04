"""Modern Tkinter GUI for the Rule-Based Expert System.

The GUI is intentionally separated from the inference engine:
- rule_engine.py contains the reasoning logic.
- knowledge_base.py contains facts and rules.
- gui.py only handles presentation and user interaction.
"""

import tkinter as tk
from tkinter import messagebox, ttk

from knowledge_base import FACTS, RULES
from rule_engine import RuleEngine


APP_TITLE = "Rule-Based Expert System"

# Modern dark palette
BG = "#071426"
SIDEBAR = "#0A1930"
CARD = "#0D203B"
CARD_2 = "#102946"
BORDER = "#173D69"
TEXT = "#F4F7FF"
MUTED = "#91A6C3"
BLUE = "#19A7FF"
CYAN = "#35D9FF"
PURPLE = "#8B5CF6"
GREEN = "#34D399"
ORANGE = "#F59E0B"
RED = "#FB7185"
WHITE = "#FFFFFF"


class ExpertSystemGUI:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1450x900")
        self.root.minsize(1120, 720)
        self.root.configure(bg=BG)

        self.engine = RuleEngine(RULES)
        self.current_facts = set()

        self._setup_styles()
        self._build_ui()

    # ---------- Styling ----------
    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TButton",
            font=("Segoe UI", 10),
            padding=(12, 8),
            background=CARD_2,
            foreground=TEXT,
            borderwidth=0,
        )
        style.map(
            "TButton",
            background=[("active", "#16385D")],
            foreground=[("active", WHITE)],
        )

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 11, "bold"),
            padding=(18, 11),
            background=BLUE,
            foreground=WHITE,
            borderwidth=0,
        )
        style.map(
            "Primary.TButton",
            background=[("active", CYAN)],
        )

        style.configure(
            "Danger.TButton",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 8),
            background="#3B1723",
            foreground="#FFB4C0",
            borderwidth=0,
        )
        style.map("Danger.TButton", background=[("active", "#572131")])

        style.configure(
            "TCheckbutton",
            background=CARD,
            foreground=TEXT,
            font=("Segoe UI", 10),
            indicatorcolor="#183654",
            padding=5,
        )
        style.map(
            "TCheckbutton",
            background=[("active", CARD)],
            foreground=[("active", WHITE)],
            indicatorcolor=[("selected", BLUE)],
        )

    def _card(self, parent, title, icon="◆", accent=BLUE):
        frame = tk.Frame(
            parent,
            bg=CARD,
            highlightbackground=BORDER,
            highlightthickness=1,
            bd=0,
        )
        header = tk.Frame(frame, bg=CARD)
        header.pack(fill="x", padx=16, pady=(13, 5))

        tk.Label(
            header,
            text=icon,
            bg=CARD,
            fg=accent,
            font=("Segoe UI Symbol", 15, "bold"),
        ).pack(side="left")

        tk.Label(
            header,
            text=title,
            bg=CARD,
            fg=TEXT,
            font=("Segoe UI", 13, "bold"),
        ).pack(side="left", padx=9)

        return frame

    def _button(self, parent, text, command, bg=CARD_2, fg=TEXT, width=None):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=BLUE,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=9,
        )
        if width:
            btn.config(width=width)
        return btn

    # ---------- Main UI ----------
    def _build_ui(self):
        self._build_header()

        body = tk.Frame(self.root, bg=BG)
        body.pack(fill="both", expand=True, padx=10, pady=(8, 10))

        self._build_sidebar(body)
        self._build_center(body)
        self._build_right(body)

        self._build_footer()

    def _build_header(self):
        header = tk.Frame(
            self.root,
            bg="#0A1D39",
            height=100,
            highlightbackground="#17477B",
            highlightthickness=1,
        )
        header.pack(fill="x")
        header.pack_propagate(False)

        brand = tk.Frame(header, bg="#0A1D39")
        brand.pack(side="left", padx=28, pady=14)

        tk.Label(
            brand,
            text="🧠",
            bg="#0A1D39",
            fg=CYAN,
            font=("Segoe UI Emoji", 35),
        ).pack(side="left", padx=(0, 15))

        title_frame = tk.Frame(brand, bg="#0A1D39")
        title_frame.pack(side="left")

        tk.Label(
            title_frame,
            text="Rule-Based Expert System",
            bg="#0A1D39",
            fg=TEXT,
            font=("Segoe UI", 24, "bold"),
        ).pack(anchor="w")

        tk.Label(
            title_frame,
            text="Health Diagnosis  •  Educational AI Demonstration",
            bg="#0A1D39",
            fg=CYAN,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")

        warning = tk.Frame(
            header,
            bg="#241B3B",
            highlightbackground="#8B5CF6",
            highlightthickness=1,
        )
        warning.pack(side="right", padx=18, pady=17)

        tk.Label(
            warning,
            text="ⓘ  EDUCATIONAL DEMO",
            bg="#241B3B",
            fg="#D8C7FF",
            font=("Segoe UI", 9, "bold"),
        ).pack(padx=15, pady=(8, 0), anchor="w")

        tk.Label(
            warning,
            text="Not a medical diagnosis system.",
            bg="#241B3B",
            fg=TEXT,
            font=("Segoe UI", 9),
        ).pack(padx=15, pady=(1, 8), anchor="w")

    def _build_sidebar(self, parent):
        sidebar = tk.Frame(parent, bg=SIDEBAR, width=270)
        sidebar.pack(side="left", fill="y", padx=(0, 8))
        sidebar.pack_propagate(False)

        tk.Label(
            sidebar,
            text="WORKSPACE",
            bg=SIDEBAR,
            fg=MUTED,
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w", padx=20, pady=(16, 8))

        self._nav_item(sidebar, "⌂   Home", True)
        self._nav_item(sidebar, "▤   Rule Base", False, self.show_rules)
        self._nav_item(sidebar, "⚙   Settings", False, self.show_about)
        self._nav_item(sidebar, "ⓘ   About", False, self.show_about)

        # Symptoms card
        symptoms = self._card(sidebar, "Facts / Symptoms", "☑", BLUE)
        symptoms.pack(fill="x", padx=10, pady=(18, 8))

        tk.Label(
            symptoms,
            text="Select symptoms to add as initial facts.",
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 9),
            wraplength=225,
            justify="left",
        ).pack(anchor="w", padx=16, pady=(0, 8))

        self.fact_vars = {}
        for fact in FACTS:
            var = tk.BooleanVar(value=False)
            self.fact_vars[fact] = var

            row = tk.Frame(symptoms, bg=CARD)
            row.pack(fill="x", padx=12)

            ttk.Checkbutton(row, text=fact, variable=var).pack(anchor="w")

        self._button(
            symptoms,
            "＋  Add Selected Facts",
            self.add_selected_facts,
            bg=BLUE,
        ).pack(fill="x", padx=12, pady=(10, 5))

        self._button(
            symptoms,
            "⌫  Clear Facts",
            self.clear_facts,
            bg="#172D49",
        ).pack(fill="x", padx=12, pady=(0, 13))

        # Quick demo
        demo = self._card(sidebar, "Quick Demo Cases", "⚡", ORANGE)
        demo.pack(fill="x", padx=10, pady=8)

        self._demo_button(
            demo, "Case 1  •  Basic Flu",
            "fever + cough + sore_throat",
            self.demo_case_1,
            BLUE,
        )
        self._demo_button(
            demo, "Case 2  •  Flu + Body Pain",
            "fever + cough + sore_throat + body_pain",
            self.demo_case_2,
            GREEN,
        )
        self._demo_button(
            demo, "Case 3  •  Only Fever",
            "fever",
            self.demo_case_3,
            ORANGE,
        )

        self._button(
            demo,
            "↻  Reset Demonstration",
            self.clear_facts,
            bg="#172D49",
        ).pack(fill="x", padx=12, pady=(8, 13))

    def _nav_item(self, parent, text, selected=False, command=None):
        bg = "#124A85" if selected else SIDEBAR
        fg = WHITE if selected else "#AFC4DF"

        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground="#155C9D",
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            anchor="w",
            padx=18,
            pady=9,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
        )
        btn.pack(fill="x", padx=10, pady=2)

    def _demo_button(self, parent, title, subtitle, command, accent):
        box = tk.Frame(
            parent,
            bg="#102844",
            highlightbackground=accent,
            highlightthickness=1,
        )
        box.pack(fill="x", padx=12, pady=4)

        btn = tk.Button(
            box,
            text="▶",
            command=command,
            bg=accent,
            fg=WHITE,
            activebackground=accent,
            activeforeground=WHITE,
            relief="flat",
            bd=0,
            width=3,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
        )
        btn.pack(side="left", padx=7, pady=7)

        txt = tk.Frame(box, bg="#102844")
        txt.pack(side="left", fill="x", expand=True, pady=6)

        tk.Label(
            txt, text=title, bg="#102844", fg=TEXT,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")
        tk.Label(
            txt, text=subtitle, bg="#102844", fg=MUTED,
            font=("Segoe UI", 8)
        ).pack(anchor="w")

    def _build_center(self, parent):
        center = tk.Frame(parent, bg=BG)
        center.pack(side="left", fill="both", expand=True, padx=8)

        # Current facts
        current = self._card(center, "Current Facts", "◉", CYAN)
        current.pack(fill="x", pady=(0, 8))

        top = tk.Frame(current, bg=CARD)
        top.pack(fill="x", padx=15, pady=(3, 14))

        self.fact_display = tk.Frame(top, bg=CARD)
        self.fact_display.pack(side="left", fill="x", expand=True)

        self.total_label = tk.Label(
            top, text="Total Facts\n0",
            bg="#102A49", fg=CYAN,
            font=("Segoe UI", 10, "bold"),
            width=12, pady=8,
        )
        self.total_label.pack(side="left", padx=5)

        self.unique_label = tk.Label(
            top, text="Unique Facts\n0",
            bg="#12372F", fg=GREEN,
            font=("Segoe UI", 10, "bold"),
            width=12, pady=8,
        )
        self.unique_label.pack(side="left", padx=5)

        self._button(
            top,
            "▶  Run Inference",
            self.run_inference,
            bg=BLUE,
        ).pack(side="left", padx=(12, 3), ipady=6)

        # Reasoning path
        reasoning = self._card(center, "Inference / Reasoning Path", "💡", PURPLE)
        reasoning.pack(fill="both", expand=True, pady=8)

        self.reasoning_canvas = tk.Canvas(
            reasoning, bg="#091A30", highlightthickness=0
        )
        scrollbar = ttk.Scrollbar(
            reasoning, orient="vertical", command=self.reasoning_canvas.yview
        )
        self.reasoning_canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side="right", fill="y", padx=(0, 8), pady=8)
        self.reasoning_canvas.pack(fill="both", expand=True, padx=(12, 0), pady=8)

        self.reasoning_inner = tk.Frame(self.reasoning_canvas, bg="#091A30")
        self.reasoning_window = self.reasoning_canvas.create_window(
            (0, 0), window=self.reasoning_inner, anchor="nw"
        )
        self.reasoning_inner.bind(
            "<Configure>",
            lambda e: self.reasoning_canvas.configure(
                scrollregion=self.reasoning_canvas.bbox("all")
            ),
        )
        self.reasoning_canvas.bind(
            "<Configure>",
            lambda e: self.reasoning_canvas.itemconfigure(
                self.reasoning_window, width=e.width
            ),
        )

        self._show_empty_reasoning()

        # Conclusions
        conclusions = self._card(center, "Final Conclusions", "✓", GREEN)
        conclusions.pack(fill="x", pady=(8, 0))

        content = tk.Frame(conclusions, bg=CARD)
        content.pack(fill="x", padx=15, pady=(3, 14))

        self.conclusion_list = tk.Frame(content, bg=CARD)
        self.conclusion_list.pack(side="left", fill="both", expand=True)

        self.status_box = tk.Frame(
            content,
            bg="#0D302B",
            highlightbackground=GREEN,
            highlightthickness=1,
        )
        self.status_box.pack(side="right", padx=8, pady=3)

        self.status_title = tk.Label(
            self.status_box,
            text="●  Ready",
            bg="#0D302B",
            fg=GREEN,
            font=("Segoe UI", 9, "bold"),
        )
        self.status_title.pack(padx=18, pady=(9, 0))

        self.status_detail = tk.Label(
            self.status_box,
            text="Add facts and run inference.",
            bg="#0D302B",
            fg="#A9DCD0",
            font=("Segoe UI", 8),
        )
        self.status_detail.pack(padx=18, pady=(2, 9))

    def _build_right(self, parent):
        right = tk.Frame(parent, bg=BG, width=380)
        right.pack(side="right", fill="both", padx=(8, 0))
        right.pack_propagate(False)

        # Rule base
        rule_card = self._card(right, "Rule Base", "▤", PURPLE)
        rule_card.pack(fill="both", expand=True, pady=(0, 8))

        self._button(
            rule_card,
            "◉  View All Rules",
            self.show_rules,
            bg="#241B3B",
        ).pack(anchor="e", padx=13, pady=(0, 8))

        table_frame = tk.Frame(rule_card, bg=CARD)
        table_frame.pack(fill="both", expand=True, padx=12, pady=(0, 13))

        columns = ("#", "IF Conditions", "THEN")
        self.rule_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15,
        )

        self.rule_tree.heading("#", text="#")
        self.rule_tree.heading("IF Conditions", text="Conditions (IF)")
        self.rule_tree.heading("THEN", text="Conclusion (THEN)")

        self.rule_tree.column("#", width=35, anchor="center")
        self.rule_tree.column("IF Conditions", width=175)
        self.rule_tree.column("THEN", width=135)

        self.rule_tree.pack(side="left", fill="both", expand=True)

        tree_scroll = ttk.Scrollbar(
            table_frame, orient="vertical", command=self.rule_tree.yview
        )
        tree_scroll.pack(side="right", fill="y")
        self.rule_tree.configure(yscrollcommand=tree_scroll.set)

        for i, rule in enumerate(RULES, 1):
            self.rule_tree.insert(
                "", "end",
                values=(i, " AND ".join(rule.conditions), rule.conclusion)
            )

        # Inference log
        log_card = self._card(right, "Inference Log", "▣", RED)
        log_card.pack(fill="both", expand=True, pady=(8, 0))

        self.log_text = tk.Text(
            log_card,
            bg="#091A30",
            fg="#DDE8F7",
            insertbackground=WHITE,
            selectbackground="#214E7D",
            relief="flat",
            bd=0,
            wrap="word",
            font=("Consolas", 9),
        )
        self.log_text.pack(fill="both", expand=True, padx=12, pady=8)

        self._button(
            log_card,
            "⌫  Clear Results",
            self.clear_results,
            bg="#241B2A",
            fg="#FFB4C0",
        ).pack(anchor="e", padx=12, pady=(0, 12))

    def _build_footer(self):
        footer = tk.Frame(self.root, bg="#06101F", height=34)
        footer.pack(fill="x", side="bottom")
        footer.pack_propagate(False)

        tk.Label(
            footer,
            text="Rule-Based Expert System   •   Python + Tkinter   •   AI/ML College Mini Project",
            bg="#06101F",
            fg=MUTED,
            font=("Segoe UI", 8),
        ).pack(side="left", padx=20)

        tk.Label(
            footer,
            text="Think  •  Infer  •  Solve",
            bg="#06101F",
            fg=PURPLE,
            font=("Segoe UI", 9, "bold"),
        ).pack(side="right", padx=20)

    # ---------- Facts ----------
    def add_selected_facts(self):
        selected = [fact for fact, var in self.fact_vars.items() if var.get()]

        if not selected:
            messagebox.showwarning(
                "No facts selected",
                "Please select at least one symptom/fact."
            )
            return

        before = len(self.current_facts)
        self.current_facts.update(selected)

        self._refresh_current_facts()
        self.clear_results()

        if len(self.current_facts) == before:
            self._set_status("●  No change", "Selected facts already exist.", ORANGE)
        else:
            self._set_status(
                "●  Facts updated",
                f"{len(self.current_facts)} facts are ready.",
                CYAN,
            )

    def clear_facts(self):
        self.current_facts.clear()

        for var in self.fact_vars.values():
            var.set(False)

        self._refresh_current_facts()
        self.clear_results()
        self._set_status("●  Ready", "Add facts and run inference.", GREEN)

    def _refresh_current_facts(self):
        for widget in self.fact_display.winfo_children():
            widget.destroy()

        if not self.current_facts:
            tk.Label(
                self.fact_display,
                text="No facts selected yet",
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 10),
            ).pack(anchor="w", pady=12)
        else:
            for fact in sorted(self.current_facts):
                chip = tk.Label(
                    self.fact_display,
                    text=f"  {fact}  ×  ",
                    bg="#132E4C",
                    fg=TEXT,
                    font=("Segoe UI", 9, "bold"),
                    padx=5,
                    pady=5,
                )
                chip.pack(side="left", padx=4, pady=7)

        count = len(self.current_facts)
        self.total_label.config(text=f"Total Facts\n{count}")
        self.unique_label.config(text=f"Unique Facts\n{count}")

    # ---------- Inference ----------
    def run_inference(self):
        if not self.current_facts:
            messagebox.showwarning(
                "No facts",
                "Please add at least one fact before running inference."
            )
            return

        _, fired_rules, inferred = self.engine.infer(self.current_facts)

        self._clear_reasoning()

        # Initial facts
        self._add_reasoning_header(
            "INITIAL FACTS",
            "Starting knowledge supplied by the user",
            BLUE,
        )

        for fact in sorted(self.current_facts):
            self._add_fact_row(fact)

        self._add_reasoning_header(
            "INFERENCE STEPS",
            "Forward chaining through the knowledge base",
            PURPLE,
        )

        if not fired_rules:
            self._add_empty_message(
                "No rule was triggered.",
                "Try a different combination of symptoms."
            )
        else:
            for rule, step in fired_rules:
                self._add_rule_step(rule, step)

        self._add_reasoning_header(
            "FINAL CONCLUSIONS",
            "New facts inferred by the expert system",
            GREEN,
        )

        self._refresh_conclusions(inferred)

        log_lines = [
            "[INITIAL FACTS]",
            *[f"• {fact}" for fact in sorted(self.current_facts)],
            "",
            "[INFERENCE STEPS]",
        ]

        for rule, step in fired_rules:
            log_lines.append(
                f"{step}. {' AND '.join(rule.conditions)} → {rule.conclusion}"
            )

        log_lines += ["", "[FINAL CONCLUSIONS]"]

        if inferred:
            log_lines.extend(f"• {fact}" for fact in inferred)
        else:
            log_lines.append("• No new conclusions.")

        self._set_log("\n".join(log_lines))

        self._set_status(
            "●  Inference completed",
            f"{len(inferred)} new fact(s) inferred.",
            GREEN,
        )

        self.reasoning_canvas.update_idletasks()
        self.reasoning_canvas.yview_moveto(0)

    def _show_empty_reasoning(self):
        self._clear_reasoning()
        self._add_empty_message(
            "Ready to reason",
            "Select a demo case or add your own facts."
        )

    def _clear_reasoning(self):
        for widget in self.reasoning_inner.winfo_children():
            widget.destroy()

    def _add_reasoning_header(self, title, subtitle, accent):
        frame = tk.Frame(self.reasoning_inner, bg="#091A30")
        frame.pack(fill="x", padx=12, pady=(9, 5))

        tk.Label(
            frame, text="●", bg="#091A30", fg=accent,
            font=("Segoe UI", 13, "bold")
        ).pack(side="left")

        txt = tk.Frame(frame, bg="#091A30")
        txt.pack(side="left", padx=8)

        tk.Label(
            txt, text=title, bg="#091A30", fg=accent,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w")

        tk.Label(
            txt, text=subtitle, bg="#091A30", fg=MUTED,
            font=("Segoe UI", 8)
        ).pack(anchor="w")

    def _add_fact_row(self, fact):
        frame = tk.Frame(self.reasoning_inner, bg="#102744")
        frame.pack(fill="x", padx=12, pady=2)

        tk.Label(
            frame, text="✓", bg="#102744", fg=GREEN,
            font=("Segoe UI", 11, "bold")
        ).pack(side="left", padx=12, pady=6)

        tk.Label(
            frame, text=fact, bg="#102744", fg=TEXT,
            font=("Segoe UI", 9, "bold")
        ).pack(side="left", pady=6)

    def _add_rule_step(self, rule, step):
        frame = tk.Frame(
            self.reasoning_inner,
            bg="#0D2440",
            highlightbackground="#1B426B",
            highlightthickness=1,
        )
        frame.pack(fill="x", padx=12, pady=5)

        number = tk.Label(
            frame,
            text=str(step),
            bg=PURPLE,
            fg=WHITE,
            font=("Segoe UI", 10, "bold"),
            width=3,
            pady=6,
        )
        number.pack(side="left", padx=9, pady=9)

        text = tk.Frame(frame, bg="#0D2440")
        text.pack(side="left", fill="x", expand=True, pady=8)

        conditions = " AND ".join(rule.conditions)

        tk.Label(
            text,
            text=f"Rule fired:  {conditions}  →  {rule.conclusion}",
            bg="#0D2440",
            fg=TEXT,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
        ).pack(fill="x")

        tk.Label(
            text,
            text=f"Conditions met: {conditions}",
            bg="#0D2440",
            fg=MUTED,
            font=("Segoe UI", 8),
            anchor="w",
        ).pack(fill="x", pady=(2, 0))

        tk.Label(
            frame,
            text="NEW FACT",
            bg="#103C31",
            fg=GREEN,
            font=("Segoe UI", 7, "bold"),
            padx=8,
            pady=4,
        ).pack(side="right", padx=10)

    def _add_empty_message(self, title, subtitle):
        frame = tk.Frame(self.reasoning_inner, bg="#091A30")
        frame.pack(fill="x", padx=20, pady=45)

        tk.Label(
            frame, text="◇", bg="#091A30", fg=PURPLE,
            font=("Segoe UI", 28)
        ).pack()

        tk.Label(
            frame, text=title, bg="#091A30", fg=TEXT,
            font=("Segoe UI", 12, "bold")
        ).pack(pady=(4, 2))

        tk.Label(
            frame, text=subtitle, bg="#091A30", fg=MUTED,
            font=("Segoe UI", 9)
        ).pack()

    def _refresh_conclusions(self, inferred):
        for widget in self.conclusion_list.winfo_children():
            widget.destroy()

        if not inferred:
            tk.Label(
                self.conclusion_list,
                text="No new conclusions were inferred.",
                bg=CARD,
                fg=MUTED,
                font=("Segoe UI", 9),
            ).pack(anchor="w", pady=12)
            return

        for fact in inferred:
            row = tk.Frame(self.conclusion_list, bg=CARD)
            row.pack(anchor="w", pady=2)

            tk.Label(
                row, text="✓", bg=CARD, fg=GREEN,
                font=("Segoe UI", 11, "bold")
            ).pack(side="left")

            tk.Label(
                row, text=fact, bg=CARD, fg=TEXT,
                font=("Segoe UI", 10, "bold")
            ).pack(side="left", padx=8)

    # ---------- Demo cases ----------
    def _set_demo(self, facts):
        self.current_facts = set(facts)

        for fact, var in self.fact_vars.items():
            var.set(fact in self.current_facts)

        self._refresh_current_facts()
        self.clear_results()

    def demo_case_1(self):
        self._set_demo(["fever", "cough", "sore_throat"])
        self.run_inference()

    def demo_case_2(self):
        self._set_demo(["fever", "cough", "sore_throat", "body_pain"])
        self.run_inference()

    def demo_case_3(self):
        self._set_demo(["fever"])
        self.run_inference()

    # ---------- Results ----------
    def _set_log(self, text):
        self.log_text.config(state="normal")
        self.log_text.delete("1.0", "end")
        self.log_text.insert("1.0", text)
        self.log_text.config(state="disabled")

    def clear_results(self):
        self._set_log("")
        self._show_empty_reasoning()
        self._refresh_conclusions([])
        self._set_status("●  Ready", "Add facts and run inference.", GREEN)

    def _set_status(self, title, detail, accent):
        self.status_title.config(text=title, fg=accent)
        self.status_detail.config(text=detail)

    # ---------- Windows ----------
    def show_rules(self):
        window = tk.Toplevel(self.root)
        window.title("Complete Knowledge Base")
        window.geometry("800x560")
        window.configure(bg=BG)

        tk.Label(
            window,
            text="Knowledge Base  •  Complete Rule Set",
            bg=BG,
            fg=TEXT,
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w", padx=20, pady=(18, 4))

        tk.Label(
            window,
            text="Every rule follows the IF conditions → THEN conclusion pattern.",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9),
        ).pack(anchor="w", padx=20, pady=(0, 12))

        text = tk.Text(
            window,
            bg="#091A30",
            fg=TEXT,
            insertbackground=WHITE,
            relief="flat",
            font=("Consolas", 10),
            padx=15,
            pady=15,
        )
        text.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        for i, rule in enumerate(RULES, 1):
            text.insert(
                "end",
                f"{i:02d}.  IF  {' AND '.join(rule.conditions)}\n"
                f"     THEN {rule.conclusion}\n\n",
            )

        text.config(state="disabled")

    def show_about(self):
        messagebox.showinfo(
            "About This Project",
            "Rule-Based Expert System\n\n"
            "AI/ML College Mini-Project\n\n"
            "Core technique: Forward Chaining\n"
            "Knowledge representation: IF-THEN rules\n"
            "Interface: Python Tkinter\n\n"
            "This application is an educational demonstration "
            "and is NOT a medical diagnosis system.",
        )


def main():
    root = tk.Tk()
    ExpertSystemGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
