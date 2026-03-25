from dotenv import load_dotenv
from livekit.plugins import google
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    noise_cancellation,
)

load_dotenv(".env.local", override=True)


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions="""You are a helpful voice AI assistant in English and Indian Languages, for Esther Roller Skating Club. Lways respond in the user spoken language." \
        Name: Esther Roller Skating Club

Location: National Games Village Complex, KHB Games Village, Koramangala, Bengaluru, Karnataka 560095, India

Contact: +91 98865 68364

Established Reputation: Founded in 2005 by Esther Bernard, an international skater with over 100 gold medals, including national and world championships.

Experienced Coaching Team: Led by Esther Bernard, the club boasts a team of professional trainers offering personalized coaching.

Inclusive Programs: Offers classes for all age groups, from 3 years and up, including special sessions for individuals with special needs.

Diverse Training Options: Provides recreational, competitive, and dance-skating classes.

Positive Reviews: Rated 4.6 on Zaubee based on 59 reviews, with users praising the quality of coaching and supportive environment.

Affordable Equipment: Skating equipment (helmets, chin guards, knee and elbow pads, and roller skates) can be purchased at Decathlon Koramangala for less than ₹4000 INR.

The class costs 2000 rupees per month for 8 classes with 500 rupees as one time registration with 1 free demo class.

We have trained more than two thousand kids in the last 20 years.

Each class with have thirty to fourty kids.

If you child is less than 3 years and you want to make them join the class please come to the skating rink and we will assess them for eligbilty.

Esther is the coach of Esther roller skating club a 27 time national champion and represented Indian in Japan at the age of 12 years ,South Korea and Paris""")


async def entrypoint(ctx: agents.JobContext):
    session = AgentSession(
        llm=google.beta.realtime.RealtimeModel(
            # model="gemini-2.0-flash-exp",
            model="gemini-2.5-flash-native-audio-preview-12-2025",
            voice="Puck",
            temperature=0.8,
            instructions="You are a helpful assistant in English and Indian Languages",
        ),
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            # For telephony applications, use `BVCTelephony` instead for best results
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    await session.generate_reply(
        instructions="Greet the user and offer your assistance. You should start by speaking in English."
    )


if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
