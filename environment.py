import random
import networkx as nx
from datetime import datetime, timedelta
from typing import Tuple, List, Dict
from models import State, Observation, Action, Reward, Transaction, AccountInfo
from tasks import TASKS, Task

class FinShieldEnv:
    def __init__(self):
        self.current_task: Task = TASKS[0]
        self.graph = nx.DiGraph()
        self.nodes_data: Dict[str, AccountInfo] = {}
        self.fraud_patterns: List[Dict[str, List[str]]] = []
        self.frozen_nodes: List[str] = []
        self.step_count = 0
        self.investigation_log: List[str] = []
        self.focus_node_id: str = ""
        self.filtered_transactions: List[Transaction] = []

    def _generate_synthetic_data(self):
        self.graph = nx.DiGraph()
        self.nodes_data = {}
        self.fraud_patterns = []
        self.frozen_nodes = []
        self.step_count = 0
        self.investigation_log = []

        # 1. Create 1000+ accounts
        for i in range(1050):
            acc_id = f"ACC_{i:04d}"
            balance = random.uniform(100, 50000)
            kyc = []
            if random.random() < 0.05: kyc.append("High-Risk Jurisdiction")
            if random.random() < 0.01: kyc.append("PEP")
            
            self.nodes_data[acc_id] = AccountInfo(
                account_id=acc_id,
                balance=balance,
                kyc_flags=kyc,
                status="Active"
            )
            self.graph.add_node(acc_id)

        # 2. Inject Fraud Patterns
        # Pattern 0: Easy Mule
        mule_id = "MULE_001"
        self.nodes_data[mule_id] = AccountInfo(
            account_id=mule_id,
            balance=150000,
            kyc_flags=["High-Risk Jurisdiction"],
            status="Active"
        )
        self.fraud_patterns.append({"type": "mule", "nodes": [mule_id]})
        
        # Pattern 1: Medium Peeling Chain
        source_id = "SOURCE_001"
        chain_nodes = [source_id]
        for i in range(10):
            target_id = f"LAYER_{i:03d}"
            chain_nodes.append(target_id)
            self.graph.add_edge(source_id, target_id, amount=1000, timestamp=datetime.now().isoformat())
        self.fraud_patterns.append({"type": "peeling_chain", "nodes": chain_nodes})

        # Pattern 2: Hard Ring
        ring_nodes = [f"RING_{i:03d}" for i in range(5)]
        for i in range(len(ring_nodes)):
            u = ring_nodes[i]
            v = ring_nodes[(i + 1) % len(ring_nodes)]
            self.graph.add_edge(u, v, amount=5000, timestamp=datetime.now().isoformat())
        self.fraud_patterns.append({"type": "ring", "nodes": ring_nodes})

        # 3. Add 10,000+ random transactions
        acc_ids = list(self.nodes_data.keys())
        for _ in range(10000):
            u, v = random.sample(acc_ids, 2)
            self.graph.add_edge(u, v, amount=random.uniform(10, 5000), timestamp=(datetime.now() - timedelta(days=random.randint(0, 30))).isoformat())

    def reset(self, task_index: int = 0) -> Observation:
        self.current_task = TASKS[task_index]
        self._generate_synthetic_data()
        self.filtered_transactions = []
        
        # Set initial focus
        if task_index == 0:
            self.focus_node_id = "MULE_001"
        elif task_index == 1:
            self.focus_node_id = "SOURCE_001"
        else:
            self.focus_node_id = "RING_000"
            
        return self._get_observation()

    def step(self, action: Action) -> Tuple[Observation, Reward, bool]:
        self.step_count += 1
        self.investigation_log.append(f"{action.command} on {action.target_id}")
        
        reward_val = 0.0
        feedback = "Action processed."
        
        # Process Action
        if action.command == "query_account":
            self.focus_node_id = action.target_id
            reward_val = 0.01 # Small exploration reward
            
        elif action.command == "trace_outbound":
            # Just updates focus for observation
            self.focus_node_id = action.target_id
            reward_val = 0.05
            
        elif action.command == "calculate_taint_score":
            # Taint score logic: higher if connected to fraud patterns
            reward_val = 0.1
            feedback = "Taint score calculated."
            
        elif action.command == "freeze_account":
            if action.target_id not in self.frozen_nodes:
                self.frozen_nodes.append(action.target_id)
                self.nodes_data[action.target_id].status = "Frozen"
                
                # Check if it was a fraud node
                is_fraud = False
                for pattern in self.fraud_patterns:
                    if action.target_id in pattern["nodes"]:
                        is_fraud = True
                        break
                
                if is_fraud:
                    reward_val = 0.2
                    feedback = "Fraudulent account frozen."
                else:
                    reward_val = -0.05
                    feedback = "False positive freeze penalized."

        elif action.command == "filter_transactions":
            self.filtered_transactions = []
            if action.target_id in self.graph:
                params = action.filter_params
                for u, v, data in self.graph.out_edges(action.target_id, data=True):
                    amount = data.get("amount", 0)
                    timestamp = data.get("timestamp", "")
                    method = data.get("method", "Wire")
                    
                    match = True
                    if params:
                        if params.min_amount is not None and amount < params.min_amount: match = False
                        if params.max_amount is not None and amount > params.max_amount: match = False
                        if params.start_date is not None and timestamp < params.start_date: match = False
                        if params.end_date is not None and timestamp > params.end_date: match = False
                        if params.method is not None and method != params.method: match = False
                    
                    if match:
                        self.filtered_transactions.append(Transaction(
                            tx_id=f"TX_{u}_{v}",
                            sender_id=u,
                            receiver_id=v,
                            amount=amount,
                            timestamp=timestamp,
                            method=method
                        ))
            reward_val = 0.05
            feedback = f"Filtered {len(self.filtered_transactions)} transactions."

        # Check for task completion bonus
        done = self.step_count >= self.current_task.max_steps
        if not done:
            # Check if all nodes in the current task's pattern are frozen
            pattern = self.fraud_patterns[TASKS.index(self.current_task)]
            if all(n in self.frozen_nodes for n in pattern["nodes"]):
                reward_val += 0.7
                feedback = "Task objective completed! Ring/Chain fully dismantled."
                done = True

        reward = Reward(value=reward_val, feedback=feedback)
        return self._get_observation(), reward, done

    def state(self) -> State:
        # Construct serializable state
        edges = []
        for u, v, data in self.graph.edges(data=True):
            edges.append(Transaction(
                tx_id=f"TX_{u}_{v}",
                sender_id=u,
                receiver_id=v,
                amount=data.get("amount", 0),
                timestamp=data.get("timestamp", ""),
                method="Wire"
            ))
            
        return State(
            nodes=self.nodes_data,
            edges=edges,
            fraud_patterns=self.fraud_patterns,
            frozen_nodes=self.frozen_nodes,
            step_count=self.step_count,
            investigation_log=self.investigation_log,
            focus_node_id=self.focus_node_id,
            filtered_transactions=self.filtered_transactions
        )

    def save_to_disk(self, filename: str = "env_checkpoint.json"):
        """Save the current environment state to a JSON file robustly."""
        import json
        import os
        import tempfile
        
        state_data = self.state().model_dump_json(indent=2)
        
        # Atomic write using a temporary file
        fd, temp_path = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(filename)))
        try:
            with os.fdopen(fd, 'w') as f:
                f.write(state_data)
            os.replace(temp_path, filename)
        except Exception as e:
            if os.path.exists(temp_path):
                os.remove(temp_path)
            raise e
            
        self.investigation_log.append(f"State saved to {filename}")

    def load_from_disk(self, filename: str = "env_checkpoint.json"):
        """Load the environment state from a JSON file."""
        import json
        import os
        if not os.path.exists(filename):
            raise FileNotFoundError(f"Checkpoint file {filename} not found.")
        
        with open(filename, "r") as f:
            data = json.load(f)
        
        loaded_state = State(**data)
        
        # Reconstruct graph and internal data
        self.graph = nx.DiGraph()
        self.nodes_data = loaded_state.nodes
        self.fraud_patterns = loaded_state.fraud_patterns
        self.frozen_nodes = loaded_state.frozen_nodes
        self.step_count = loaded_state.step_count
        self.investigation_log = loaded_state.investigation_log
        self.focus_node_id = loaded_state.focus_node_id
        self.filtered_transactions = loaded_state.filtered_transactions
        
        for tx in loaded_state.edges:
            self.graph.add_edge(
                tx.sender_id, 
                tx.receiver_id, 
                amount=tx.amount, 
                timestamp=tx.timestamp
            )
        
        self.investigation_log.append(f"State loaded from {filename}")

    def _get_observation(self) -> Observation:
        focus_info = self.nodes_data.get(self.focus_node_id)
        
        # Get transactions for focus node
        txs = []
        if self.focus_node_id in self.graph:
            for u, v, data in self.graph.out_edges(self.focus_node_id, data=True):
                txs.append(Transaction(
                    tx_id=f"TX_{u}_{v}",
                    sender_id=u,
                    receiver_id=v,
                    amount=data.get("amount", 0),
                    timestamp=data.get("timestamp", ""),
                    method="Wire"
                ))
        
        # Calculate a mock taint score
        taint = 0.0
        for pattern in self.fraud_patterns:
            if self.focus_node_id in pattern["nodes"]:
                taint = 0.95
                break
        if taint == 0: taint = random.uniform(0, 0.3)

        return Observation(
            focus_node=focus_info,
            recent_transactions=txs[:10], # Limit for observation
            filtered_transactions=self.filtered_transactions,
            taint_score=taint,
            investigation_log=self.investigation_log[-5:],
            budget_remaining=self.current_task.max_steps - self.step_count
        )
