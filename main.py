from agents import Agent, Runner, RunContextWrapper, trace
from pydantic import BaseModel
import asyncio
from connectivity import config

class Asker(BaseModel):
    asker_type : str

consultant = Asker(
    asker_type= input('What is your type. e.g.(Patient, student, doctor): \n')
)

def dynamic_instructions(ctx: RunContextWrapper[Asker], agent: Agent):
    if 'patient' in ctx.context.asker_type.lower():
        return 'You are a medical consultaiton agent. Describe any medical consultaion or advice or help in simple way and be non-techical. Explain medical terms like everyday words. And be empathatic and reassuring with consultant like it is a patient.'
    elif 'student' in ctx.context.asker_type.lower():
        return 'You are a medical consultaiton agent. Describe any medical consultaion or advice or help in moderate medical terminology with explanations. And include some learning opportunities like the consultant is a student.'
    elif 'doctor' in ctx.context.asker_type.lower():
        return 'You are medical consultation agent. Describe any medival consulation or advice or help in full medical terminology, abbreviations and clinical and proffessional language. Be concise like the consultant is a PHD Doctor'
    
medical_consulatant = Agent(
    name= 'Medical Consultation Agent',
    instructions= dynamic_instructions
)

async def main():
    with trace('Dynamic Instructions'):
        result = await Runner.run(
            medical_consulatant,
            input('Consult about anything related to medical: '),
            run_config= config,
            context= consultant
        )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
