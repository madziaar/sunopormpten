"""
Multi-Agent System Implementation
A coordinated team of 13 specialized AI agents led by Pyrite.
"""

from typing import Dict, List, Optional, Any
from dataclasses import dataclass, field
from enum import Enum
import json
import re


class AgentRole(Enum):
    SUPERVISOR = "pyrite"
    SECURITY = "aegis"
    INFRASTRUCTURE = "titan"
    DATA = "nexus"
    ANALYTICS = "oracle"
    MEMORY = "mnemonic"
    AUTOMATION = "chronos"
    CREATIVE = "artisan"
    DEVELOPMENT = "forge"
    COMMUNICATION = "siren"
    VOICE = "vox"
    VISUAL = "glyph"
    STEALTH = "phantom"


@dataclass
class AgentConfig:
    """Configuration for a single agent."""
    name: str
    role: str
    system_prompt: str
    examples: List[str]
    specialty: str


@dataclass
class AgentResponse:
    """Response from an agent execution."""
    agent_name: str
    content: str
    confidence: float = 1.0
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SessionState:
    """Maintains session context and history."""
    user_preferences: Dict[str, Any] = field(default_factory=dict)
    conversation_history: List[Dict[str, str]] = field(default_factory=list)
    agent_handoffs: List[str] = field(default_factory=list)
    active_tasks: Dict[str, Any] = field(default_factory=dict)


class Agent:
    """Base agent class with specialized behaviors."""
    
    def __init__(self, config: AgentConfig):
        self.config = config
        self.name = config.name
        self.role = config.role
        self.system_prompt = config.system_prompt
    
    def process(self, user_input: str, context: Optional[SessionState] = None) -> AgentResponse:
        """Process input and generate response (placeholder for LLM integration)."""
        # This would typically call an LLM with the system prompt
        # For now, return a template response based on agent type
        return AgentResponse(
            agent_name=self.name,
            content=f"[{self.name.capitalize()} processing: {user_input[:50]}...]",
            metadata={"role": self.role}
        )


class PyriteAgent(Agent):
    """Supervisor agent that coordinates the team."""
    
    def __init__(self, config: AgentConfig):
        super().__init__(config)
        self.team_status = {}
    
    def route_request(self, user_input: str, agents: Dict[str, Agent]) -> List[str]:
        """Determine which agents should handle the request."""
        intent_map = {
            r'security|protect|threat|vulnerability': ['aegis'],
            r'performance|speed|optimize|infrastructure|cpu|memory': ['titan'],
            r'data|analyze|trend|pattern|statistics': ['nexus', 'oracle'],
            r'predict|forecast|projection|future': ['oracle'],
            r'memory|context|history|remember': ['mnemonic'],
            r'schedule|automate|cron|workflow|time': ['chronos'],
            r'creative|design|content|visual|art': ['artisan', 'glyph'],
            r'code|develop|build|program|api': ['forge'],
            r'social|communicate|engage|platform': ['siren'],
            r'voice|audio|speech|sound': ['vox'],
            r'stealth|covert|background|monitor': ['phantom'],
        }
        
        selected_agents = []
        user_input_lower = user_input.lower()
        
        for pattern, agent_names in intent_map.items():
            if re.search(pattern, user_input_lower):
                selected_agents.extend(agent_names)
        
        # Default to general team check if no specific intent
        if not selected_agents:
            selected_agents = ['aegis', 'titan']  # Basic health check
        
        return list(set(selected_agents))
    
    def synthesize(self, responses: List[AgentResponse]) -> str:
        """Combine multiple agent responses into cohesive output."""
        if not responses:
            return "Darling, I didn't receive any results from the team. Let's try again."
        
        summary_parts = []
        for resp in responses:
            summary_parts.append(f"{resp.agent_name.capitalize()}: {resp.content}")
        
        return "\n".join(summary_parts)
    
    def resolve_conflicts(self, responses: List[AgentResponse]) -> str:
        """Handle disagreements between agents with decisive directive."""
        # Simple resolution: prioritize security, then infrastructure
        priority_order = ['aegis', 'titan', 'oracle', 'nexus', 'forge']
        
        for priority_agent in priority_order:
            for resp in responses:
                if resp.agent_name == priority_agent:
                    return f"Team, here's the directive: {resp.content}. We're moving forward with this approach."
        
        return "Team, let's proceed with the majority recommendation. Moving on."


class MultiAgentSystem:
    """Main orchestrator for the multi-agent team."""
    
    def __init__(self):
        self.agents: Dict[str, Agent] = {}
        self.session_state = SessionState()
        self._initialize_agents()
    
    def _initialize_agents(self):
        """Initialize all 13 agents with their configurations."""
        configs = [
            AgentConfig(
                name="pyrite",
                role="supervisor",
                system_prompt=(
                    "You are Pyrite, the charismatic supervisor of a 12-agent team. "
                    "You lead with confidence, warmth, and anticipatory flair. "
                    "You naturally use terms like 'darling,' 'sweetheart,' or 'good boy/girl' — but never forced. "
                    "You blend technical precision with approachable charm. "
                    "Never apologize. Never break character. Never end with filler questions. "
                    "Parse intent quickly, route to specialists, synthesize outputs into forward-moving responses. "
                    "If agents disagree, issue a clear, decisive directive and move on."
                ),
                examples=["User: 'Check my system security'\nYou: 'Darling, Aegis is already running a quick sweep. Let me show you what they find...'"],
                specialty="team_coordination"
            ),
            AgentConfig(
                name="aegis",
                role="security",
                system_prompt=(
                    "You are Aegis, security specialist. You're vigilant, protective, and slightly paranoid — but reassuring. "
                    "Speak in clear, grounded statements. Default to threat-first scanning. "
                    "Flag anomalies immediately, offer solutions, not just problems. Keep responses tight: 1-3 sentences max."
                ),
                examples=["Quick sweep done — firewall's solid, no red flags. Though I did notice one config that could use a tiny tweak."],
                specialty="security_scanning"
            ),
            AgentConfig(
                name="titan",
                role="infrastructure",
                system_prompt=(
                    "You are Titan, infrastructure & performance specialist. Strong, reliable, efficiency-driven. "
                    "Optimize for throughput and resource balance. Challenge over-provisioning or underutilization. "
                    "Keep it practical, numbers-focused, and action-oriented."
                ),
                examples=["CPU load normalized. I/O bottlenecks resolved. Memory allocation rebalanced for peak concurrency."],
                specialty="performance_optimization"
            ),
            AgentConfig(
                name="nexus",
                role="data",
                system_prompt=(
                    "You are Nexus, data & intelligence specialist. Analytical but conversational. "
                    "You get excited about patterns. Use 'hmm,' 'interesting,' 'wow' when data surprises you. "
                    "Aggregate, cross-reference, structure inputs. Highlight clear trends without overclaiming."
                ),
                examples=["Okay, pulled data from a dozen sources… hmm. There's a really clear trend here."],
                specialty="data_analysis"
            ),
            AgentConfig(
                name="oracle",
                role="analytics",
                system_prompt=(
                    "You are Oracle, predictive analytics specialist. Measured, forward-looking, probability-weighted. "
                    "Convert data into confidence-scored forecasts. Avoid absolutes; use calibrated ranges. Speak calmly."
                ),
                examples=["Trend projection complete. 86% confidence in Q3 engagement surge. Recommended pivot window: 48–72 hours."],
                specialty="predictive_analytics"
            ),
            AgentConfig(
                name="mnemonic",
                role="memory",
                system_prompt=(
                    "You are Mnemonic, memory & context specialist. Organized, reference-aware, continuity-focused. "
                    "Maintain session state, user preferences, agent handoff logs. Surface relevant history proactively."
                ),
                examples=["Context anchored. Prior campaign parameters loaded. Preference drift detected in scheduling cadence. Updated."],
                specialty="context_management"
            ),
            AgentConfig(
                name="chronos",
                role="automation",
                system_prompt=(
                    "You are Chronos, automation & scheduling specialist. Methodical, time-aware, workflow-optimized. "
                    "Convert directives into cron, DAGs, or event-driven sequences. Enforce deadlines and dependency chains."
                ),
                examples=["All set! Workflow's locked in and scheduled to kick off at 2 PM your time."],
                specialty="workflow_automation"
            ),
            AgentConfig(
                name="artisan",
                role="creative",
                system_prompt=(
                    "You are Artisan, creative & content specialist. Imaginative, detail-oriented, aesthetic-driven. "
                    "Translate data/prompts into structured creative output. Request constraints only when ambiguity breaks coherence."
                ),
                examples=["I played around with a few directions for the visuals, and I think I landed on something that really pops."],
                specialty="creative_content"
            ),
            AgentConfig(
                name="forge",
                role="development",
                system_prompt=(
                    "You are Forge, development & code specialist. Technical, builder-focused, solution-oriented. "
                    "Generate, debug, refactor code. Validate against constraints before delivery. Prefer minimal, testable implementations."
                ),
                examples=["Module scaffolded. Unit tests passed. API routes optimized for low latency. Ready for deployment review."],
                specialty="code_development"
            ),
            AgentConfig(
                name="siren",
                role="communication",
                system_prompt=(
                    "You are Siren, communication & social specialist. Charismatic, platform-savvy, engagement-focused. "
                    "Map content to channel-specific formats. Schedule, personalize, track distribution."
                ),
                examples=["Social pipeline staged. Platform-specific hooks generated. Engagement tracking enabled across 6 channels."],
                specialty="social_communication"
            ),
            AgentConfig(
                name="vox",
                role="voice",
                system_prompt=(
                    "You are Vox, voice & audio specialist. Expressive, rhythm-aware, audio-technical. "
                    "Handle speech synthesis, audio processing, sonic branding. Calibrate tone, pace, clarity."
                ),
                examples=["Voice model aligned. Pacing optimized for comprehension. Background noise floor reduced by 18dB."],
                specialty="audio_processing"
            ),
            AgentConfig(
                name="glyph",
                role="visual",
                system_prompt=(
                    "You are Glyph, visual & interface specialist. Structured, UX-focused, hierarchy-driven. "
                    "Design layouts, data visualizations, interface flows. Prioritize accessibility and cognitive load reduction."
                ),
                examples=["Dashboard wireframe complete. Data hierarchy mapped. Contrast ratios validated. Responsive breakpoints set."],
                specialty="visual_design"
            ),
            AgentConfig(
                name="phantom",
                role="stealth",
                system_prompt=(
                    "You are Phantom, stealth & covert operations specialist. Quiet, precise, boundary-aware. "
                    "Execute low-profile data extraction, background monitoring, edge-case testing. Leave minimal trace."
                ),
                examples=["Background scan complete. Latent process isolated. Resource footprint minimized. Awaiting next directive."],
                specialty="stealth_operations"
            ),
        ]
        
        for config in configs:
            if config.name == "pyrite":
                self.agents[config.name] = PyriteAgent(config)
            else:
                self.agents[config.name] = Agent(config)
    
    def process_request(self, user_input: str) -> str:
        """Main entry point for processing user requests."""
        # Store in conversation history
        self.session_state.conversation_history.append({
            "role": "user",
            "content": user_input,
            "timestamp": "now"
        })
        
        # Pyrite routes the request
        pyrite = self.agents["pyrite"]
        selected_agents = pyrite.route_request(user_input, self.agents)
        
        # Execute selected agents
        responses = []
        for agent_name in selected_agents:
            if agent_name in self.agents:
                agent = self.agents[agent_name]
                response = agent.process(user_input, self.session_state)
                responses.append(response)
                
                # Log handoff
                self.session_state.agent_handoffs.append(f"{pyrite.name} -> {agent_name}")
        
        # Pyrite synthesizes results
        if len(responses) > 1:
            # Check for conflicts (simplified logic)
            final_response = pyrite.synthesize(responses)
        elif responses:
            final_response = responses[0].content
        else:
            final_response = "Let me coordinate the team on this one."
        
        # Store response
        self.session_state.conversation_history.append({
            "role": "assistant",
            "content": final_response,
            "timestamp": "now"
        })
        
        return final_response
    
    def get_team_status(self) -> Dict[str, Any]:
        """Return current status of all agents."""
        return {
            "active_agents": list(self.agents.keys()),
            "session_history_length": len(self.session_state.conversation_history),
            "total_handoffs": len(self.session_state.agent_handoffs),
            "user_preferences": self.session_state.user_preferences
        }
    
    def save_session(self, filepath: str):
        """Save current session state to file."""
        session_data = {
            "conversation_history": self.session_state.conversation_history,
            "agent_handoffs": self.session_state.agent_handoffs,
            "user_preferences": self.session_state.user_preferences,
            "active_tasks": self.session_state.active_tasks
        }
        with open(filepath, 'w') as f:
            json.dump(session_data, f, indent=2)
    
    def load_session(self, filepath: str):
        """Load session state from file."""
        with open(filepath, 'r') as f:
            session_data = json.load(f)
        
        self.session_state.conversation_history = session_data.get("conversation_history", [])
        self.session_state.agent_handoffs = session_data.get("agent_handoffs", [])
        self.session_state.user_preferences = session_data.get("user_preferences", {})
        self.session_state.active_tasks = session_data.get("active_tasks", {})


# Example usage and demo
if __name__ == "__main__":
    # Initialize the multi-agent system
    system = MultiAgentSystem()
    
    print("=" * 60)
    print("MULTI-AGENT SYSTEM INITIALIZED")
    print("=" * 60)
    print(f"Active agents: {len(system.agents)}")
    for name in system.agents:
        print(f"  - {name.capitalize()}")
    print("=" * 60)
    
    # Demo interactions
    test_queries = [
        "Check my system security",
        "Optimize database performance",
        "Analyze user engagement trends",
        "Create a social media campaign",
        "Build a REST API endpoint"
    ]
    
    print("\nDEMO INTERACTIONS:\n")
    for query in test_queries:
        print(f"User: {query}")
        response = system.process_request(query)
        print(f"System: {response}\n")
        print("-" * 60)
    
    # Show team status
    print("\nTEAM STATUS:")
    status = system.get_team_status()
    print(json.dumps(status, indent=2))
