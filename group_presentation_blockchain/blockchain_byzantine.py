import tkinter as tk
from tkinter import ttk
import random
import math

NODE_RADIUS = 22


class ByzantineSimulator:

    def __init__(self, root):

        self.root = root
        self.root.title("Byzantine Generals Problem Simulator")
        self.root.geometry("1000x720")

        self.nodes = []
        self.messages = []

        self.create_gui()

    # --------------------------------------------------

    def create_gui(self):

        controls = ttk.Frame(self.root, padding=10)
        controls.pack(fill="x")

        ttk.Label(controls, text="Generals").grid(row=0, column=0)

        self.num_generals = tk.IntVar(value=7)

        ttk.Spinbox(
            controls,
            from_=4,
            to=12,
            width=5,
            textvariable=self.num_generals
        ).grid(row=0, column=1)

        ttk.Label(controls, text="Traitors").grid(row=0, column=2)

        self.num_traitors = tk.IntVar(value=2)

        ttk.Spinbox(
            controls,
            from_=0,
            to=5,
            width=5,
            textvariable=self.num_traitors
        ).grid(row=0, column=3)

        ttk.Label(controls, text="Commander Order").grid(row=0, column=4)

        self.order = tk.StringVar(value="ATTACK")

        ttk.Combobox(
            controls,
            values=["ATTACK", "RETREAT"],
            textvariable=self.order,
            state="readonly",
            width=10
        ).grid(row=0, column=5)

        ttk.Button(
            controls,
            text="Generate Network",
            command=self.generate_network
        ).grid(row=0, column=6, padx=10)

        ttk.Button(
            controls,
            text="Phase 1",
            command=self.phase1
        ).grid(row=0, column=7)

        ttk.Button(
            controls,
            text="Phase 2",
            command=self.phase2
        ).grid(row=0, column=8)

        ttk.Button(
            controls,
            text="Phase 3",
            command=self.phase3
        ).grid(row=0, column=9)

        self.canvas = tk.Canvas(
            self.root,
            width=960,
            height=460,
            bg="white"
        )

        self.canvas.pack(pady=10)

        self.output = tk.Text(
            self.root,
            height=12,
            font=("Consolas", 10)
        )

        self.output.pack(fill="both", expand=True)

    # --------------------------------------------------

    def log(self, text):

        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)

    # --------------------------------------------------

    def generate_network(self):

        self.canvas.delete("all")
        self.output.delete("1.0", tk.END)

        self.nodes.clear()
        self.messages.clear()

        n = self.num_generals.get()

        f = min(self.num_traitors.get(), n - 1)

        traitors = set(random.sample(range(n), f))

        cx = 480
        cy = 220
        radius = 180

        for i in range(n):

            angle = 2 * math.pi * i / n

            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)

            role = "Traitor" if i in traitors else "Honest"

            color = "tomato" if role == "Traitor" else "lightgreen"

            self.canvas.create_oval(
                x - NODE_RADIUS,
                y - NODE_RADIUS,
                x + NODE_RADIUS,
                y + NODE_RADIUS,
                fill=color
            )

            if i == 0:
                label = "C"
            else:
                label = str(i)

            self.canvas.create_text(
                x,
                y,
                text=label,
                font=("Arial", 11, "bold")
            )

            self.nodes.append({
                "id": i,
                "role": role,
                "x": x,
                "y": y,
                "received": None,
                "decision": None
            })

        self.log("Network Generated\n")

        self.log("Commander = Node C")

        for node in self.nodes:
            self.log(
                f"General {node['id']} : {node['role']}"
            )

        # --------------------------------------------------
        # Animate a moving message between two generals
        # --------------------------------------------------

    def animate_message(self, x1, y1, x2, y2, color, text):

        packet = self.canvas.create_oval(
            x1 - 6, y1 - 6,
            x1 + 6, y1 + 6,
            fill=color,
            outline=color
        )

        label = self.canvas.create_text(
            x1,
            y1 - 15,
            text=text,
            fill=color,
            font=("Arial", 9, "bold")
        )

        steps = 25
        dx = (x2 - x1) / steps
        dy = (y2 - y1) / steps

        def move(step=0):
            if step >= steps:
                return

            self.canvas.move(packet, dx, dy)
            self.canvas.move(label, dx, dy)

            self.root.after(
                25,
                lambda: move(step + 1)
            )

        move()

        # --------------------------------------------------
        # PHASE 1
        # Commander broadcasts the order
        # --------------------------------------------------

    def phase1(self):

        self.output.delete("1.0", tk.END)

        self.log("==============")
        self.log("PHASE 1")
        self.log("Commander Broadcast")
        self.log("==============\n")

        commander = self.nodes[0]

        order = self.order.get()

        delay = 0

        for node in self.nodes[1:]:

            if commander["role"] == "Honest":

                msg = order

            else:

                msg = random.choice(
                    ["ATTACK", "RETREAT"]
                )

            node["received"] = msg

            color = "blue" if msg == "ATTACK" else "orange"

            self.canvas.after(

                delay,

                lambda c=commander,
                       n=node,
                       col=color,
                       m=msg:

                self.animate_message(
                    c["x"], c["y"],
                    n["x"], n["y"],
                    col,
                    m[0]
                )

            )

            self.canvas.after(

                delay,

                lambda n=node, m=msg:

                self.log(
                    f"Commander -> General {n['id']} : {m}"
                )

            )

            delay += 700

        # --------------------------------------------------
        # PHASE 2
        # Lieutenants forward messages
        # --------------------------------------------------

    def phase2(self):

        self.log("\n==============")
        self.log("PHASE 2")
        self.log("Lieutenants Forward Messages")
        self.log("==============\n")

        delay = 0

        for sender in self.nodes[1:]:

            for receiver in self.nodes[1:]:

                if sender["id"] == receiver["id"]:
                    continue

                if sender["role"] == "Honest":

                    msg = sender["received"]

                else:

                    msg = random.choice(
                        ["ATTACK", "RETREAT"]
                    )

                color = "blue" if msg == "ATTACK" else "orange"

                self.canvas.after(

                    delay,

                    lambda s=sender,
                           r=receiver,
                           c=color,
                           m=msg:

                    self.animate_message(
                        s["x"], s["y"],
                        r["x"], r["y"],
                        c,
                        m[0]
                    )

                )

                self.canvas.after(

                    delay,

                    lambda s=sender,
                           r=receiver,
                           m=msg:

                    self.log(
                        f"G{s['id']} -> G{r['id']} : {m}"
                    )

                )

                if "votes" not in receiver:
                    receiver["votes"] = []

                receiver["votes"].append(msg)

                delay += 350

        # --------------------------------------------------
        # PHASE 3
        # Each honest general makes an independent decision
        # --------------------------------------------------

    def phase3(self):

        self.log("\n==============================")
        self.log("PHASE 3")
        self.log("Consensus Decision")
        self.log("==============================\n")

        honest_decisions = []

        for node in self.nodes[1:]:

            # Skip traitors when determining final agreement
            if node["role"] == "Traitor":
                self.log(f"General {node['id']} (Traitor) - ignored")
                continue

            # Votes received from Phase 2
            votes = node.get("votes", []).copy()

            # Include the commander's original message
            if node["received"]:
                votes.append(node["received"])

            attack = votes.count("ATTACK")
            retreat = votes.count("RETREAT")

            if attack > retreat:
                decision = "ATTACK"
                colour = "blue"

            elif retreat > attack:
                decision = "RETREAT"
                colour = "orange"

            else:
                decision = "NO CONSENSUS"
                colour = "red"

            node["decision"] = decision

            honest_decisions.append(decision)

            self.log(f"General {node['id']}")
            self.log(f" Votes: {votes}")
            self.log(f" Decision: {decision}\n")

            # Highlight the node with its decision
            x = node["x"]
            y = node["y"]

            self.canvas.create_text(
                x,
                y + 32,
                text=decision[0],
                fill=colour,
                font=("Arial", 10, "bold")
            )

        # -----------------------------------------
        # Global Consensus
        # -----------------------------------------

        self.log("--------------------------------")

        if len(set(honest_decisions)) == 1:

            self.log("RESULT")
            self.log("✔ All honest generals agree.")
            self.log(f"Consensus = {honest_decisions[0]}")

        else:

            self.log("RESULT")
            self.log("✖ Honest generals disagree.")
            self.log("Consensus FAILED")

        # -----------------------------------------
        # Byzantine Fault Tolerance Analysis
        # -----------------------------------------

        n = self.num_generals.get()
        f = self.num_traitors.get()

        max_fault = (n - 1) // 3

        self.log("\n--------------------------------")
        self.log("BFT ANALYSIS")
        self.log("--------------------------------")

        self.log(f"Total Generals : {n}")
        self.log(f"Traitors       : {f}")
        self.log(f"Maximum Faults : {max_fault}")

        if f <= max_fault:

            self.log("\n✔ Byzantine Fault Tolerance condition satisfied")
            self.log(f"{n} ≥ {3 * f + 1}")

        else:

            self.log("\n✖ Too many traitors.")
            self.log("Consensus cannot be guaranteed.")


root = tk.Tk()

app = ByzantineSimulator(root)

root.mainloop()
