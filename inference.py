import os
import asyncio
import json
import sys
from openai import AsyncOpenAI
from environment import FinShieldEnv
from models import Action
from tasks import TASKS

async def main():
    # 1. Initialize Client
    api_base_url = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
    model_name = os.getenv("MODEL_NAME", "gpt-4-turbo-preview")
    hf_token = os.getenv("HF_TOKEN")

    if not hf_token:
        print("Error: HF_TOKEN environment variable is not set.")
        sys.exit(1)

    client = AsyncOpenAI(
        api_key=hf_token,
        base_url=api_base_url
    )

    env = FinShieldEnv()

    print("[START] Starting FinShield-Graph-V1 Investigation Evaluation")
    sys.stdout.flush()

    for i, task in enumerate(TASKS):
        print(f"\n--- Task {i+1}: {task.name} ({task.difficulty}) ---")
        obs = env.reset(i)
        done = False
        step = 0

        while not done:
            # 2. Prepare Prompt with Chain-of-Thought
            prompt = f"""
            You are an automated fraud investigator for a Tier-1 bank.
            Current Observation: {obs.model_dump_json()}
            
            Task Objective: {task.description}
            
            Analyze the transaction graph, KYC flags, and taint scores.
            Reflect on the data using Chain-of-Thought.
            Then, choose an action to investigate or mitigate fraud.
            
            Respond with a JSON object matching the Action model:
            {{
                "command": "query_account" | "trace_outbound" | "calculate_taint_score" | "freeze_account",
                "target_id": string,
                "reasoning": "Your step-by-step reflection and justification"
            }}
            """

            # 3. Call LLM
            response = await client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )

            action_data = json.loads(response.choices[0].message.content)
            action = Action(**action_data)

            # 4. Step Environment
            obs, reward, done = env.step(action)
            
            # 5. Log Step
            print(f"[STEP] Step {step}: Command={action.command}, Target={action.target_id}, Reward={reward.value:.4f}")
            print(f"Reasoning: {action.reasoning}")
            sys.stdout.flush()
            step += 1

        # 6. Grade Task
        final_state = env.state()
        score = task.grade(final_state)
        print(f"Task {i+1} Final Score: {score:.2f}")
        sys.stdout.flush()

    print("[END] Evaluation Complete")
    sys.stdout.flush()

if __name__ == "__main__":
    asyncio.run(main())
