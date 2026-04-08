from fastapi import FastAPI, HTTPException
from environment import FinShieldEnv
from models import Action, Observation, Reward, State, TransactionFilter
from tasks import TASKS
from pydantic import BaseModel
from typing import Dict, Any

app = FastAPI(
    title="FinShield-Graph-V1 API",
    description="REST API for interacting with the FinShield fraud investigation environment.",
    version="1.0.0"
)

# Initialize the environment
env = FinShieldEnv()

class ResetRequest(BaseModel):
    task_index: int = 0

class FilterRequest(BaseModel):
    target_id: str
    params: TransactionFilter

class CheckpointRequest(BaseModel):
    filename: str = "env_checkpoint.json"

class StepResponse(BaseModel):
    observation: Observation
    reward: Reward
    done: bool

@app.get("/")
async def root():
    return {
        "message": "FinShield-Graph-V1 OpenEnv Server is running.",
        "endpoints": {
            "reset": "/reset (POST)",
            "step": "/step (POST)",
            "filter": "/filter (POST)",
            "tasks": "/tasks (GET)",
            "state": "/state (GET)",
            "save": "/save (POST)",
            "load": "/load (POST)"
        }
    }

@app.post("/save")
async def save_checkpoint(req: CheckpointRequest = CheckpointRequest()):
    """Save the current environment state to a file."""
    try:
        env.save_to_disk(req.filename)
        return {"message": f"State successfully saved to {req.filename}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/load", response_model=Observation)
async def load_checkpoint(req: CheckpointRequest = CheckpointRequest()):
    """Load the environment state from a file."""
    try:
        env.load_from_disk(req.filename)
        # Return the new observation after loading
        return env._get_observation()
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/reset", response_model=Observation)
async def reset(req: ResetRequest = ResetRequest()):
    """Reset the environment to a clean state for a specific task."""
    try:
        return env.reset(req.task_index)
    except IndexError:
        raise HTTPException(status_code=400, detail="Invalid task_index. Must be 0, 1, or 2.")

@app.post("/filter", response_model=StepResponse)
async def filter_tx(req: FilterRequest):
    """Convenience endpoint for filtering transactions."""
    action = Action(
        command="filter_transactions",
        target_id=req.target_id,
        filter_params=req.params,
        reasoning="API call to filter transactions."
    )
    obs, reward, done = env.step(action)
    return StepResponse(
        observation=obs,
        reward=reward,
        done=done
    )

@app.post("/step", response_model=StepResponse)
async def step(action: Action):
    """Execute an action in the environment and return the resulting observation and reward."""
    obs, reward, done = env.step(action)
    return StepResponse(
        observation=obs,
        reward=reward,
        done=done
    )

@app.get("/tasks")
async def list_tasks():
    """List all available investigation tasks and their descriptions."""
    return [
        {
            "index": i,
            "name": task.name,
            "difficulty": task.difficulty,
            "description": task.description,
            "max_steps": task.max_steps
        }
        for i, task in enumerate(TASKS)
    ]

@app.get("/state", response_model=State)
async def get_state():
    """Retrieve the full underlying state of the environment (Internal/Debug only)."""
    return env.state()

if __name__ == "__main__":
    import uvicorn
    import os
    # Use port 7860 as required for HF Spaces, or default to 3000 for local dev
    port = int(os.getenv("PORT", 7860))
    uvicorn.run(app, host="0.0.0.0", port=port)
