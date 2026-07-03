import tkinter as tk
from tkinter import ttk
import random
import math

NODE_RADIUS = 22


class InstantFinalitySimulator:

    def __init__(self, root):

        self.root = root
        self.root.title("Instant Finality Simulator")
        self.root.geometry("1100x730")

        self.validators = []

        self.current_block = None

        self.blockchain = []

        self.create_gui()

    # --------------------------------------------------

    def create_gui(self):

        top = ttk.Frame(self.root, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="Validators").grid(row=0, column=0)

        self.num_validators = tk.IntVar(value=7)

        ttk.Spinbox(
            top,
            from_=4,
            to=12,
            width=5,
            textvariable=self.num_validators
        ).grid(row=0, column=1)

        ttk.Label(top, text="Sender").grid(row=0, column=2)

        self.sender = tk.StringVar(value="Alice")

        ttk.Entry(
            top,
            textvariable=self.sender,
            width=10
        ).grid(row=0, column=3)

        ttk.Label(top, text="Receiver").grid(row=0, column=4)

        self.receiver = tk.StringVar(value="Bob")

        ttk.Entry(
            top,
            textvariable=self.receiver,
            width=10
        ).grid(row=0, column=5)

        ttk.Label(top, text="Amount").grid(row=0, column=6)

        self.amount = tk.IntVar(value=10)

        ttk.Entry(
            top,
            textvariable=self.amount,
            width=6
        ).grid(row=0, column=7)

        ttk.Button(
            top,
            text="Generate Validators",
            command=self.generate_network
        ).grid(row=0, column=8, padx=5)

        ttk.Button(
            top,
            text="Create Block",
            command=self.create_block
        ).grid(row=0, column=9)

        ttk.Button(
            top,
            text="Vote",
            command=self.vote
        ).grid(row=0, column=10)

        ttk.Button(
            top,
            text="Finalize",
            command=self.finalize_block
        ).grid(row=0, column=11)

        ttk.Button(
            top,
            text="Double Spend",
            command=self.double_spend
        ).grid(row=0, column=12)

        self.canvas = tk.Canvas(
            self.root,
            width=1000,
            height=350,
            bg="white"
        )

        self.canvas.pack(pady=10)

        info = ttk.Frame(self.root)
        info.pack(fill="x")

        self.block_status = ttk.Label(
            info,
            text="Current Block : None"
        )

        self.block_status.pack(side="left", padx=20)

        bottom = ttk.Frame(self.root)
        bottom.pack(fill="both", expand=True)

        chain_frame = ttk.LabelFrame(
            bottom,
            text="Blockchain"
        )

        chain_frame.pack(
            side="left",
            padx=5,
            fill="y"
        )

        self.chain = tk.Listbox(
            chain_frame,
            width=30,
            height=12
        )

        self.chain.pack()

        self.chain.insert(tk.END, "Genesis Block")

        log_frame = ttk.LabelFrame(
            bottom,
            text="Log"
        )

        log_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        self.output = tk.Text(
            log_frame,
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

        self.validators = []

        n = self.num_validators.get()

        cx = 500
        cy = 170
        radius = 140

        for i in range(n):
            angle = 2 * math.pi * i / n

            x = cx + radius * math.cos(angle)
            y = cy + radius * math.sin(angle)

            self.canvas.create_oval(
                x - NODE_RADIUS,
                y - NODE_RADIUS,
                x + NODE_RADIUS,
                y + NODE_RADIUS,
                fill="lightgreen"
            )

            self.canvas.create_text(
                x,
                y,
                text=f"V{i + 1}",
                font=("Arial", 10, "bold")
            )

            self.validators.append({
                "id": i,
                "vote": None
            })

        self.output.delete("1.0", tk.END)

        self.log("Validator network created.")

    # --------------------------------------------------

    def create_block(self):

        self.current_block = {

            "sender": self.sender.get(),

            "receiver": self.receiver.get(),

            "amount": self.amount.get(),

            "status": "Pending"

        }

        self.block_status.config(

            text=f"Current Block : {self.current_block['sender']} -> {self.current_block['receiver']} ({self.current_block['amount']})   Pending"

        )

        self.log("\nNew block created.")

        self.log(
            f"{self.current_block['sender']} -> {self.current_block['receiver']} : {self.current_block['amount']}"
        )

        # --------------------------------------------------
        # Animate a validator vote
        # --------------------------------------------------

    def animate_vote(self, x1, y1, x2, y2, colour, label):
        packet = self.canvas.create_oval(
            x1 - 5, y1 - 5,
            x1 + 5, y1 + 5,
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

        steps = 20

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

    # --------------------------------------------------
    # PHASE 2
    # Validator Voting
    # --------------------------------------------------

    def vote(self):

        if self.current_block is None:
            self.log("\nCreate a block first.")
            return

        self.log("\n========================")
        self.log("VALIDATOR VOTING")
        self.log("========================")

        yes = 0
        no = 0

        cx = 500
        cy = 170

        delay = 0

        for i, validator in enumerate(self.validators):

            # 85% chance of approval
            if random.random() < 0.85:

                validator["vote"] = "YES"

                colour = "green"

                yes += 1

            else:

                validator["vote"] = "NO"

                colour = "red"

                no += 1

            angle = 2 * math.pi * i / len(self.validators)

            x = cx + 140 * math.cos(angle)
            y = cy + 140 * math.sin(angle)

            self.root.after(

                delay,

                lambda x=x,
                       y=y,
                       c=colour,
                       t=validator["vote"][0]:

                self.animate_vote(
                    x,
                    y,
                    cx,
                    cy,
                    c,
                    t
                )

            )

            self.root.after(

                delay,

                lambda i=i,
                       v=validator["vote"]:

                self.log(
                    f"Validator V{i + 1} votes {v}"
                )

            )

            delay += 350

        threshold = (2 * len(self.validators)) // 3 + 1

        self.root.after(

            delay + 300,

            lambda:
            self.log(
                f"\nYES Votes : {yes}"
            )

        )

        self.root.after(

            delay + 600,

            lambda:
            self.log(
                f"NO Votes  : {no}"
            )

        )

        self.root.after(

            delay + 900,

            lambda:
            self.log(
                f"Threshold : {threshold}"
            )

        )

        if yes >= threshold:

            self.current_block["approved"] = True

            self.root.after(

                delay + 1200,

                lambda:
                self.log(
                    "\n✔ Two-thirds agreement achieved."
                )

            )

            self.root.after(

                delay + 1500,

                lambda:
                self.log(
                    "Block is ready for FINALIZATION."
                )

            )

        else:

            self.current_block["approved"] = False

            self.root.after(

                delay + 1200,

                lambda:
                self.log(
                    "\n✖ Consensus failed."
                )

            )

            self.root.after(

                delay + 1500,

                lambda:
                self.log(
                    "Block remains PENDING."
                )

            )

        # --------------------------------------------------
        # PHASE 3
        # FINALIZE BLOCK
        # --------------------------------------------------

    def finalize_block(self):

        if self.current_block is None:
            self.log("\nNo block has been created.")
            return

        if not self.current_block.get("approved", False):
            self.log("\nBlock cannot be finalized.")
            self.log("Two-thirds agreement was not reached.")
            return

        if self.current_block["status"] == "Finalized":
            self.log("\nBlock is already finalized.")
            return

        self.current_block["status"] = "Finalized"

        self.blockchain.append(self.current_block.copy())

        self.chain.insert(
            tk.END,
            f"Block {len(self.blockchain)} : "
            f"{self.current_block['sender']} → "
            f"{self.current_block['receiver']} "
            f"({self.current_block['amount']})"
        )

        self.block_status.config(
            text=f"Current Block : {self.current_block['sender']} → "
                 f"{self.current_block['receiver']} "
                 f"({self.current_block['amount']})   FINALIZED"
        )

        self.log("\n================================")
        self.log("BLOCK FINALIZED")
        self.log("================================")

        self.log("✔ Deterministic Finality Achieved")
        self.log("✔ Block permanently committed")
        self.log("✔ Block cannot be modified")

        # --------------------------------------------------
        # DOUBLE SPENDING DEMONSTRATION
        # --------------------------------------------------

    def double_spend(self):

        if len(self.blockchain) == 0:
            self.log("\nNo finalized transactions exist.")
            return

        sender = self.sender.get()
        receiver = self.receiver.get()
        amount = self.amount.get()

        self.log("\n================================")
        self.log("DOUBLE SPENDING CHECK")
        self.log("================================")

        conflict = False

        for block in self.blockchain:

            if (block["sender"] == sender and
                    block["amount"] == amount):
                conflict = True

                self.log(
                    f"Existing finalized transaction:"
                )

                self.log(
                    f"{block['sender']} → "
                    f"{block['receiver']} "
                    f"({block['amount']})"
                )

                break

        if conflict:

            self.log("\n✖ DOUBLE SPENDING DETECTED")
            self.log("Transaction Rejected")
            self.log("Reason: Previous finalized transaction already spent these funds.")

        else:

            self.log("\n✔ No conflict detected.")
            self.log("Transaction may proceed.")

        # --------------------------------------------------
        # OPTIONAL
        # Attempt to modify a finalized block
        # --------------------------------------------------

    def modify_finalized_block(self):

        if len(self.blockchain) == 0:
            self.log("\nNo finalized block exists.")
            return

        self.log("\n================================")
        self.log("MODIFICATION ATTEMPT")
        self.log("================================")

        self.log("Attempting to modify finalized block...")

        self.log("✖ Modification Rejected")

        self.log("Reason: Block has deterministic finality.")


root = tk.Tk()

app = InstantFinalitySimulator(root)

root.mainloop()
