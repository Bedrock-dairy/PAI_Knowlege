# WHAT WE ARE BUILDING
We are building a personalised AI agent that is dialed into peoples goal, interests, project and passions. To almost bring a more holistic approach to AI. Rather one that is perfectly dialed in for you.

## It has taken inspiration from different projects to create one WHole:
1- HERMES- The agent from Nous researchers is the main block built for the AI. Super powerful and connected to multiple AI APIs, and message channels (telegram, discord, email, etc.). Heavily using it's memory, accessibility and Goals.

2- Obsidian- Andrej Karpathy talked heavily about his LLM Wiki. A concept that uses Claude code/ othe AI and Obsidian together. WHere sources are saved under a folder. These sources are proceedingly extracted with key information, concepts, definitions and understanding are ordered inside a Wiki of knowledge. Where there are intelinking understanding and references to the different concepts extracted. THIS IS THE AI's Knowledge base. Grows as memory, interest, research and projects are being researched.

3- TELOS- This is a concept developed by Daniel Miessler. It is a method of articulating a person's personal context so that they, and AI, can better understand them and help them improve. We map Goals, Mission, Energy, Projects, Interest etc. To complete and make the AI understand the person.


# Where we are right now
PAI is an agent you can install on Hermes from this repository (see [README.md](README.md)). It is made for one person, on a home server with a local Qwen model, and is reached by Telegram. It passed a test install, but has not run on the real server yet.

- Built: TELOS intake, second brain, business growth, GitHub work, briefings.
- The team has a separate bot. It shares the knowledge base in Google Drive, not the private vault.
- Not built yet: the tools marked below, and everything needed to sell it.

# WHERE we want to go
A $100 monthly subscription for business men, entrepreneurs and higher end users. These are the target market. A product to elevate these people through AI that can make them better and achieve their goals personal and business. All deployed on VPS and initialized on individual Docker's to be seperated from each other.
Scaled ideally to 100 people.

# Tools and Integrations
Claude and chatgpt cost $20 per month. Clearly we need to differentiate ourselves by usefullness and tools to make it more useful.
The most essential will be:
- Firecrawl (Hermes can already read web pages. Add this if that is not enough)
- Browserbase (Hermes already has a browser tool. Same)
- Yt-transcript (Hermes ships a `youtube-content` skill. Fabric from Daniel Miessler may process it better)
- NOT BUILT: Vapi mcp (Give Hermes the ability to call and make appointments)
- in built goals from Hermes (send `/goal`)
- NOT BUILT: Link payment system (optional)

