import tkinter as tk
from tkinter import ttk
import random
import math

NODE_RADIUS = 22


class TendermintSimulator:

    def __init__(self, root):

        self.root = root
        self.root.title("Tendermint Consensus Simulator")
        self.root.geometry("1100x750")

        self.validators = []

        self.height = 1
        self.round = 0
        self.proposer = 0

        self.create_gui()

    # ----------------------------------------------------
    # GUI
    # ----------------------------------------------------

    def create_gui(self):

        top = ttk.Frame(self.root, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="Validators").grid(row=0, column=0)

        self.num_validators = tk.IntVar(value=6)

        ttk.Spinbox(
            top,
            from_=4,
            to=10,
            width=5,
            textvariable=self.num_validators
        ).grid(row=0, column=1)

        ttk.Button(
            top,
            text="Generate Network",
            command=self.generate_network
        ).grid(row=0, column=2, padx=10)

        ttk.Button(
            top,
            text="Propose",
            command=self.propose
        ).grid(row=0, column=3)

        ttk.Button(
            top,
            text="Prevote",
            command=self.prevote
        ).grid(row=0, column=4)

        ttk.Button(
            top,
            text="Precommit",
            command=self.precommit
        ).grid(row=0, column=5)

        ttk.Button(
            top,
            text="Commit",
            command=self.commit
        ).grid(row=0, column=6)

        ttk.Button(
            top,
            text="Auto Run",
            command=self.auto_run
        ).grid(row=0, column=7)

        info = ttk.Frame(self.root)
        info.pack(fill="x")

        self.height_label = ttk.Label(info, text="Height : 1")
        self.height_label.pack(side="left", padx=20)

        self.round_label = ttk.Label(info, text="Round : 0")
        self.round_label.pack(side="left", padx=20)

        self.proposer_label = ttk.Label(info, text="Proposer : V1")
        self.proposer_label.pack(side="left", padx=20)

        self.canvas = tk.Canvas(
            self.root,
            width=1000,
            height=420,
            bg="white"
        )

        self.canvas.pack(pady=10)

        bottom = ttk.Frame(self.root)
        bottom.pack(fill="both", expand=True)

        blockchain_frame = ttk.LabelFrame(
            bottom,
            text="Blockchain"
        )

        blockchain_frame.pack(
            side="left",
            fill="y",
            padx=5
        )

        self.chain = tk.Listbox(
            blockchain_frame,
            width=25,
            height=12
        )

        self.chain.pack()

        self.chain.insert(tk.END, "Genesis Block")

        log_frame = ttk.LabelFrame(
            bottom,
            text="Consensus Log"
        )

        log_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        self.output = tk.Text(
            log_frame,
            height=14,
            font=("Consolas",10)
        )

        self.output.pack(fill="both", expand=True)

    # ----------------------------------------------------

    def log(self, text):

        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)

    # ----------------------------------------------------

    def generate_network(self):

        self.canvas.delete("all")

        self.validators.clear()

        n = self.num_validators.get()

        cx = 500
        cy = 200
        radius = 160

        for i in range(n):

            angle = (2 * math.pi * i) / n

            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)

            colour = "gold" if i == self.proposer else "lightgreen"

            self.canvas.create_oval(
                x-NODE_RADIUS,
                y-NODE_RADIUS,
                x+NODE_RADIUS,
                y+NODE_RADIUS,
                fill=colour
            )

            self.canvas.create_text(
                x,
                y,
                text=f"V{i+1}",
                font=("Arial",10,"bold")
            )

            self.validators.append({
                "id": i,
                "x": x,
                "y": y,
                "locked": False,
                "vote": None
            })

        self.update_labels()

        self.output.delete("1.0",tk.END)

        self.log("Validator network created.\n")

        self.log(
            f"Current proposer : Validator {self.proposer+1}"
        )

    # ----------------------------------------------------

    def update_labels(self):

        self.height_label.config(
            text=f"Height : {self.height}"
        )

        self.round_label.config(
            text=f"Round : {self.round}"
        )

        self.proposer_label.config(
            text=f"Proposer : V{self.proposer+1}"
        )

    # ----------------------------------------------------

    def rotate_proposer(self):

        self.proposer += 1

        if self.proposer >= len(self.validators):

            self.proposer = 0

        self.generate_network()

    # ----------------------------------------------------
    # PLACEHOLDERS
    # ----------------------------------------------------

    # ----------------------------------------------------
    # Animate a packet moving between validators
    # ----------------------------------------------------

    def animate_packet(self, x1, y1, x2, y2, colour, label):

        packet = self.canvas.create_oval(
            x1 - 6, y1 - 6,
            x1 + 6, y1 + 6,
            fill=colour,
            outline=colour
        )

        txt = self.canvas.create_text(
            x1,
            y1 - 15,
            text=label,
            fill=colour,
            font=("Arial", 9, "bold")
        )

        steps = 25

        dx = (x2 - x1) / steps
        dy = (y2 - y1) / steps

        def move(step=0):
            if step >= steps:
                return

            self.canvas.move(packet, dx, dy)
            self.canvas.move(txt, dx, dy)

            self.root.after(
                30,
                lambda: move(step + 1)
            )

        move()

    # ----------------------------------------------------
    # PHASE 1
    # PROPOSE
    # ----------------------------------------------------

    def propose(self):

        self.log("\n===========================")
        self.log("PHASE 1 : PROPOSE")
        self.log("===========================")

        proposer = self.validators[self.proposer]

        block = f"Block {self.height}"

        self.log(
            f"\nValidator {self.proposer + 1} proposes {block}\n"
        )

        delay = 0

        for validator in self.validators:

            if validator["id"] == proposer["id"]:
                continue

            self.canvas.after(

                delay,

                lambda p=proposer,
                       v=validator:

                self.animate_packet(

                    p["x"],
                    p["y"],
                    v["x"],
                    v["y"],
                    "blue",
                    "B"

                )

            )

            self.canvas.after(

                delay,

                lambda v=validator:

                self.log(
                    f"Proposal sent to Validator {v['id'] + 1}"
                )

            )

            delay += 500

    # ----------------------------------------------------
    # PHASE 2
    # PREVOTE
    # ----------------------------------------------------

    def prevote(self):

        self.log("\n===========================")
        self.log("PHASE 2 : PREVOTE")
        self.log("===========================")

        yes_votes = 0

        required = (2 * len(self.validators)) // 3 + 1

        delay = 0

        for validator in self.validators:

            # 80% probability of YES
            if random.random() < 0.9:

                vote = "YES"

                colour = "green"

                yes_votes += 1

            else:

                vote = "NO"

                colour = "red"

            validator["vote"] = vote

            proposer = self.validators[self.proposer]

            self.canvas.after(

                delay,

                lambda v=validator,
                       p=proposer,
                       c=colour,
                       t=vote:

                self.animate_packet(

                    v["x"],
                    v["y"],
                    p["x"],
                    p["y"],
                    c,
                    t[0]

                )

            )

            self.canvas.after(

                delay,

                lambda v=validator,
                       t=vote:

                self.log(
                    f"Validator {v['id'] + 1} votes {t}"
                )

            )

            delay += 350

        self.root.after(

            delay + 300,

            lambda:

            self.log(
                f"\nYES Votes : {yes_votes}/{len(self.validators)}"
            )

        )

        self.root.after(

            delay + 600,

            lambda:

            self.log(
                f"Required : {required}"
            )

        )

        if yes_votes >= required:

            self.root.after(

                delay + 900,

                lambda:

                self.log(
                    "\n✔ Proposal received enough prevotes."
                )

            )

        else:

            self.root.after(

                delay + 900,

                lambda:

                self.log(
                    "\n✖ Timeout - insufficient prevotes."
                )

            )

            self.round += 1

            self.root.after(

                delay + 1200,

                lambda:

                self.log(
                    f"Moving to Round {self.round}"
                )

            )

            self.root.after(

                delay + 1500,

                self.update_labels

            )

            self.root.after(

                delay + 1800,

                self.rotate_proposer

            )

    # ----------------------------------------------------
    # PHASE 3
    # PRECOMMIT
    # ----------------------------------------------------

    def precommit(self):

        self.log("\n===========================")
        self.log("PHASE 3 : PRECOMMIT")
        self.log("===========================")

        yes_votes = sum(1 for v in self.validators if v["vote"] == "YES")
        required = (2 * len(self.validators)) // 3 + 1

        if yes_votes >= required:

            self.log("\nEnough YES votes received.")
            self.log("Validators lock on the proposed block.\n")

            for validator in self.validators:

                if validator["vote"] == "YES":
                    validator["locked"] = True

                    x = validator["x"]
                    y = validator["y"]

                    self.canvas.create_text(
                        x,
                        y + 30,
                        text="LOCK",
                        fill="blue",
                        font=("Arial", 9, "bold")
                    )

                    self.log(
                        f"Validator {validator['id'] + 1} locked the block."
                    )

        else:

            self.log("\nNot enough YES votes.")
            self.log("Precommit failed.")
            self.log("Consensus stops for this round.")

    # ----------------------------------------------------
    # PHASE 4
    # COMMIT
    # ----------------------------------------------------

    def commit(self):

        self.log("\n===========================")
        self.log("PHASE 4 : COMMIT")
        self.log("===========================")

        locked = sum(1 for v in self.validators if v["locked"])

        required = (2 * len(self.validators)) // 3 + 1

        if locked >= required:

            self.log("\nBlock committed successfully.")

            self.chain.insert(
                tk.END,
                f"Height {self.height} : Block {self.height}"
            )

            self.height += 1
            self.round = 0

            self.update_labels()

            self.log(f"Blockchain height is now {self.height}")

            # Prepare next round

            for validator in self.validators:
                validator["locked"] = False
                validator["vote"] = None

            self.rotate_proposer()

        else:

            self.log("\nCommit failed.")
            self.log("Block was not finalized.")

    # ----------------------------------------------------
    # AUTO RUN
    # ----------------------------------------------------

    def auto_run(self):

        self.log("\n===========================")
        self.log("AUTOMATIC CONSENSUS")
        self.log("===========================\n")

        self.propose()

        self.root.after(

            3500,

            self.prevote

        )

        self.root.after(

            7500,

            self.precommit

        )

        self.root.after(

            10000,

            self.commit

        )


root = tk.Tk()

app = TendermintSimulator(root)

root.mainloop()