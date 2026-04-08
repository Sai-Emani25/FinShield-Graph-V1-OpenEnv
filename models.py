from pydantic import BaseModel, Field
from typing import List, Dict, Optional, Literal

class Transaction(BaseModel):
    """A single transaction record."""
    tx_id: str = Field(..., description="Unique transaction identifier.")
    sender_id: str = Field(..., description="Account ID of the sender.")
    receiver_id: str = Field(..., description="Account ID of the receiver.")
    amount: float = Field(..., description="Transaction amount.")
    timestamp: str = Field(..., description="ISO 8601 timestamp.")
    method: str = Field(..., description="Transfer method (e.g., Wire, ACH, Crypto-Bridge).")

class AccountInfo(BaseModel):
    """KYC and status information for an account."""
    account_id: str = Field(..., description="Unique account identifier.")
    balance: float = Field(..., description="Current account balance.")
    kyc_flags: List[str] = Field(default_factory=list, description="Risk flags (e.g., 'High-Risk Jurisdiction', 'PEP').")
    status: Literal["Active", "Frozen", "Under Investigation"] = Field("Active", description="Current account status.")

class TransactionFilter(BaseModel):
    """Parameters for filtering transactions."""
    min_amount: Optional[float] = Field(None, description="Minimum transaction amount.")
    max_amount: Optional[float] = Field(None, description="Maximum transaction amount.")
    start_date: Optional[str] = Field(None, description="ISO 8601 start timestamp.")
    end_date: Optional[str] = Field(None, description="ISO 8601 end timestamp.")
    method: Optional[str] = Field(None, description="Filter by transfer method.")

class Observation(BaseModel):
    """What the agent sees at each step."""
    focus_node: Optional[AccountInfo] = Field(None, description="Detailed info for the account currently being inspected.")
    recent_transactions: List[Transaction] = Field(default_factory=list, description="List of transactions related to the focus node.")
    filtered_transactions: List[Transaction] = Field(default_factory=list, description="Transactions matching the last filter criteria.")
    taint_score: Optional[float] = Field(None, description="Calculated risk score for the focus node (0.0 to 1.0).")
    investigation_log: List[str] = Field(default_factory=list, description="History of actions taken in this episode.")
    budget_remaining: int = Field(..., description="Number of queries remaining before the investigation must close.")

class Action(BaseModel):
    """Actions the agent can take to investigate or mitigate fraud."""
    command: Literal["query_account", "trace_outbound", "calculate_taint_score", "freeze_account", "filter_transactions"] = Field(
        ..., description="The investigation command to execute."
    )
    target_id: str = Field(..., description="The ID of the account to target.")
    filter_params: Optional[TransactionFilter] = Field(None, description="Parameters for the filter_transactions command.")
    reasoning: str = Field(..., description="Chain-of-thought reasoning for this action.")

class Reward(BaseModel):
    """The reward signal provided to the agent."""
    value: float = Field(..., description="The numeric reward value [0, 1].")
    feedback: str = Field(..., description="Brief explanation of the reward component.")

class State(BaseModel):
    """The full internal state of the transaction graph (Internal Only)."""
    # Note: In a real implementation, this would hold the NetworkX graph object or a representation of it.
    # For the Pydantic model, we store the serializable components.
    nodes: Dict[str, AccountInfo]
    edges: List[Transaction]
    fraud_patterns: List[Dict[str, List[str]]] = Field(..., description="Indices of nodes involved in hidden fraud rings/chains.")
    frozen_nodes: List[str] = Field(default_factory=list)
    step_count: int = 0
    investigation_log: List[str] = Field(default_factory=list)
    focus_node_id: str = ""
    filtered_transactions: List[Transaction] = Field(default_factory=list)
