=== Document parser messages ===
Warning: RapidOCR is missing. Install for much improved OCR results.
**LEARNING ROADMAP  |  2026 EDITION** 

## **Agentic AI Roadmap** 

From LLM fundamentals to production-ready agents 

###### **AGENTIC AI IS** 

LLM  +  Tools  +  Memory  +  Decision-making  +  Planning  +  Execution 

**2 Tool Calling** 

- **1 LLM Fundamentals** 

- **3 Agent Loop** 

**4 Memory** 

- **5 RAG + Agents** 

**6 Planning** 

- **7 Frameworks** 

- **8 Production** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0001-13.png)


8 phases  |  7 projects  |  Self-paced 

### **Roadmap at a glance** 

Follow the phases in order. Each one builds on the last, and every phase ends with something you can actually build. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0002-02.png)


<!-- Start of picture text -->
LLM Tools Memory<br>Decision-making Planning Execution<br><!-- End of picture text -->

##### **THE 8 PHASES** 

|**#**|**Phase**|**Focus**|**You build**|
|---|---|---|---|
|**01**|**LLM Fundamentals**|How LLMs work under the hood|CLI AI Assistant|
|**02**|**Tool Calling**|Give the model tools|Personal AI Assistant with 5 tools|
|**03**|**Agent Loop**|Think, act, observe, repeat|Research Agent|
|**04**|**Memory**|Short-term and long-term state|Personal AI Assistant with Memory|
|**05**|**RAG + Agents**|Retrieval decided by the agent|Agentic Document Assistant|
|**06**|**Planning & Multi-Step**<br>**Agents**|Decompose and execute tasks|AI Research Agent|
|**07**|**Agent Frameworks**|Graph-based orchestration|Multi-agent system|
|**08**|**Production Agents**|Ship it reliably|Production AI assistant|



Agentic AI Roadmap 

Page 1 

###### **PHASE 1** 

#### **LLM Fundamentals** 

Goal: understand what an agent is actually doing. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0003-03.png)


<!-- Start of picture text -->
01<br><!-- End of picture text -->

##### **WHAT YOU WILL LEARN** 

|I|LLM APIs|ISystem / user prompts|
|---|---|---|
|I|Structured output / JSON|IFunction / tool calling|
|I|Streaming|IContext windows|



I  Tokens 

##### **ARCHITECTURE** 

**User LLM Response CLI AI Assistant BUILD** A command-line assistant: User, LLM, Response. 

Agentic AI Roadmap 

Page 2 

###### **PHASE 2** 

#### **Tool Calling** 

This is where Agentic AI really starts. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0004-03.png)


<!-- Start of picture text -->
02<br><!-- End of picture text -->

##### **WHAT YOU WILL LEARN** 

|IWhat is a tool?|ITool schemas|
|---|---|
|IFunction calling|IMultiple tools|
|ITool selection|ITool errors|



I  Tool results fed back to the LLM 

##### **TOOLS TO BUILD** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0004-08.png)


<!-- Start of picture text -->
get_weather() search_web() calculate() get_current_time()<br>ARCHITECTURE<br>Weather Tool<br>User LLM Calculator<br>Search Tool<br>Personal AI Assistant with 5 tools<br>BUILD<br>Start with the four tools above and add a fifth of your own.<br><!-- End of picture text -->

Agentic AI Roadmap 

Page 3 


![](extracted_images/Agentic_AI_Roadmap.pdf-0005-00.png)


<!-- Start of picture text -->
PHASE 3<br>Agent Loop<br><!-- End of picture text -->

Learn the core agent pattern. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0005-02.png)


<!-- Start of picture text -->
03<br><!-- End of picture text -->

##### **WHAT YOU WILL LEARN** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0005-04.png)


<!-- Start of picture text -->
I  ReAct pattern I  Tool, observation, reasoning loop<br>I  Agent state I  Stop conditions<br>I  Max iterations I  Error handling<br>ARCHITECTURE<br>User LLM Decide what to do Tool<br>Tool result LLM Decide again Final answer<br>HOW THE LOOP ENDS<br>The agent keeps cycling through  decide, act, observe  until a stop condition is met or the maximum number of<br>iterations is reached.<br><!-- End of picture text -->

**Research Agent BUILD** Ask: _"Find the latest information about PGVector and compare it with Qdrant."_ The agent searches the web, reads results, searches more if necessary, compares, and writes the answer. 

Agentic AI Roadmap 

Page 4 

###### **PHASE 4** 

#### **Memory** 

Give your agent short-term and long-term memory. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0006-03.png)


<!-- Start of picture text -->
04<br><!-- End of picture text -->

##### **SHORT-TERM MEMORY: CONVERSATION STATE** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0006-05.png)


<!-- Start of picture text -->
User My name is Rolex<br>Assistant Nice to meet you.<br>User What's my name?<br>Assistant Rolex<br><!-- End of picture text -->


![](extracted_images/Agentic_AI_Roadmap.pdf-0006-06.png)


<!-- Start of picture text -->
I  Conversation state I  Checkpoints I  Session memory<br><!-- End of picture text -->

##### **LONG-TERM MEMORY** 

Store information in: 

|**PostgreSQL**|**Redis**|**Vector DB**|
|---|---|---|
|IMemory extraction|IMemory retrieval||
|IUser preferences|ISemantic memory||



|**BUILD**|**Personal AI Assistant with Memory**<br>Extend your assistant so it remembers within a session and across sessions.|
|---|---|



Agentic AI Roadmap 

Page 5 


![](extracted_images/Agentic_AI_Roadmap.pdf-0007-00.png)


<!-- Start of picture text -->
PHASE 5<br>RAG + Agents<br><!-- End of picture text -->

You already know RAG, now combine it with agents. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0007-02.png)


<!-- Start of picture text -->
05<br><!-- End of picture text -->

##### **WHAT YOU WILL LEARN** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0007-04.png)


<!-- Start of picture text -->
I  Agent decides whether RAG is needed I  Retriever<br>I  Reranker I  Context assembly<br><!-- End of picture text -->

I  LLM generation 


![](extracted_images/Agentic_AI_Roadmap.pdf-0007-06.png)


<!-- Start of picture text -->
ARCHITECTURE<br>Agent Decides if RAG is needed Retriever<br>Reranker Context LLM<br><!-- End of picture text -->

##### **DECIDING WHEN TO RETRIEVE** 

**"What does my college attendance policy say?" "What is 25 × 43?"** Agent decides: **needs knowledge** Agent decides: **no RAG needed** Action: search documents (RAG) Action: use the calculator tool **Agentic Document Assistant BUILD** An agent that chooses between document search and other tools per question. 

Agentic AI Roadmap 

Page 6 


![](extracted_images/Agentic_AI_Roadmap.pdf-0008-00.png)


<!-- Start of picture text -->
PHASE 6<br><!-- End of picture text -->

#### **Planning & Multi-Step Agents** 

Move beyond simple tool calling. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0008-03.png)


<!-- Start of picture text -->
06<br><!-- End of picture text -->

##### **WHAT YOU WILL LEARN** 

- I  Task decomposition I  Planning I  Sequential execution I  Parallel execution I  Conditional branching I  Retry I  Reflection I  Human-in-the-loop 

##### **ARCHITECTURE** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0008-07.png)


<!-- Start of picture text -->
Planner<br>Search information Extract information Analyze Generate report Review report<br>EXAMPLE FLOW<br>Request:  "Build a report about AI agents"  >  Planner runs the five steps above  >   Final report .<br><!-- End of picture text -->

**AI Research Agent BUILD** Given "Build a report about AI agents", the planner coordinates every step through to a final report. 

Agentic AI Roadmap 

Page 7 

###### **PHASE 7** 

#### **Agent Frameworks** 

Don't learn five frameworks at once. Start with one. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0009-03.png)


<!-- Start of picture text -->
07<br><!-- End of picture text -->

##### **WHAT YOU WILL LEARN** 

I  State I  Nodes 

I  Edges 

I  Checkpoints 

I  Conditional edges I  Human-in-the-loop 

I  Subgraphs 

##### **ARCHITECTURE** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0009-11.png)


<!-- Start of picture text -->
START Planner Research Writer Reviewer<br><!-- End of picture text -->

###### **GRAPH BEHAVIOUR** 

A Search tool connects at the Research node, and the Reviewer can send work back to Research for another pass before the Writer's output is finalised. 

##### **RECOMMENDED: LANGGRAPH** 

###### **START HERE** 

Learn **LangGraph** first and go deep. Then optionally explore the alternatives below, but don't jump between frameworks early. 

||**CrewAI**<br>**AutoGen**|**OpenAI Agents SDK**|
|---|---|---|
|**BUILD**|**Multi-agent system**<br>Model the planner, researcher, writer and reviewer as graph nodes.||



Agentic AI Roadmap 

Page 8 

###### **PHASE 8** 

#### **Production Agents** 

This is where you become job- and project-ready. 

# **08** 

##### **WHAT YOU WILL LEARN** 

|I|Authentication|IRate limiting|
|---|---|---|
|I|Background jobs|IPersistent state|
|I|Logging|ITracing|
|I|Evaluation|ICost monitoring|
|I|Tool security|IGuardrails|



##### **BACKEND** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0010-07.png)


<!-- Start of picture text -->
FastAPI PostgreSQL Redis Docker<br><!-- End of picture text -->

##### **ARCHITECTURE** 


![](extracted_images/Agentic_AI_Roadmap.pdf-0010-09.png)


<!-- Start of picture text -->
React FastAPI Agent<br>Agent<br>LLM Tools RAG Memory PostgreSQL Redis<br>Production AI assistant<br>BUILD<br>Ship the full stack: React frontend, FastAPI backend, agent with LLM, tools, RAG and memory.<br><!-- End of picture text -->

Agentic AI Roadmap 

Page 9 

### **Your learning path** 

Because you already know the fundamentals of RAG, this shortened route skips ahead and adds multi-agent systems on the way to production. 


![](extracted_images/Agentic_AI_Roadmap.pdf-0011-02.png)


<!-- Start of picture text -->
LLM Fundamentals Tool Calling Agent Loop<br>Memory RAG + Agents Planning<br>LangGraph Multi-Agent Systems Production Agents<br><!-- End of picture text -->

##### **PROJECTS TO BUILD** 

|**Stage**|**Project**|
|---|---|
|**1**|**Tool-calling assistant**|
|**2**|**Web research agent**|
|**3**|**Memory assistant**|
|**4**|**Agentic RAG**|
|**5**|**Research agent**|
|**6**|**Multi-agent system**|
|**7**|**Production AI assistant**|



Agentic AI Roadmap 

Page 10 