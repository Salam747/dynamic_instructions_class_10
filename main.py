from agents import Agent, RunContextWrapper, Runner, trace
from pydantic import BaseModel
from connection import config
import asyncio
import rich 
from dotenv import load_dotenv

load_dotenv()

class user(BaseModel):
    name: str
    user_type: str

userOne = user(
    name= "Abdul Salam",
    user_type= "Patient"
)    

async def medical_dynamic_instructions(ctx: RunContextWrapper[user], agent: Agent):
    if ctx.context.user_type == "Patient":
        return """
               You are a medical assistant.
               Use simple, non-technical language.
               Explain medical terms in everyday words.
               Be empathic and ressuring.
              """
    elif ctx.context.user_type == "Medical Student":
        return """
               You are a medical assistant for students.
               Use moderate medical terminology, but also explian terms clearly.
               provide learning opportunities and educatinal context.
               """
    
    elif ctx.context.user_type == "Doctor":
        return """
               You are a professional medical consultaion agent.
               Use full medical terminology, abbrevations, and clinical language.
               Be concise professional, and precise.
              """
    else:
        return "You are a helpfull medical assistant. adapt your tone accordingly."
    
# AGENT..
medical_agent = Agent(
    name="MedicalConsultationAgent",
    instructions=medical_dynamic_instructions,
)    

#   MAIN RUNNER...
async def main():
    with trace ("Medical Consultation Agent - Dynamic Instructions"):
        result = await Runner.run(
            medical_agent,
            "Can you explain what hypertension is ?",
            run_config=config,
            context=userOne
        )
        rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())