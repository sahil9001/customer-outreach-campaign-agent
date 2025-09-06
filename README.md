# Customer Outreach Campaign Crew

Welcome to the Customer Outreach Campaign Crew project, powered by [crewAI](https://crewai.com). This system is designed to automate and optimize customer outreach campaigns using a multi-agent AI approach. The crew consists of specialized sales agents that work together to identify high-value leads and create personalized outreach campaigns.

## Overview

This project implements a two-agent system for customer outreach:

1. **Sales Representative Agent**: Identifies and profiles high-value leads that match your ideal customer profile
2. **Lead Sales Representative Agent**: Creates personalized, compelling communications for nurturing leads

The system uses advanced tools including sentiment analysis, web search, and file reading capabilities to gather comprehensive information about potential customers and craft targeted outreach campaigns.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Configuration

**Important**: This project is configured to use Ollama with the `deepseek-r1` model running locally on `http://localhost:11434`. Make sure you have Ollama installed and the model running before executing the crew.

**Environment Setup**:
- Install and run Ollama with the `deepseek-r1` model
- For web search functionality, you'll need a Serper API key (add to `.env` file)

**Customization Options**:
- Modify `src/customer_outreach_campaign/config/agents.yaml` to customize agent roles, goals, and backstories
- Modify `src/customer_outreach_campaign/config/tasks.yaml` to adjust task descriptions and expected outputs
- Modify `src/customer_outreach_campaign/crew.py` to add custom tools, change LLM settings, or adjust crew configuration
- Modify `src/customer_outreach_campaign/main.py` to customize the input parameters for your outreach campaigns
- Add customer preferences and context in `knowledge/user_preference.txt`

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the Customer Outreach Campaign Crew, assembling the sales agents and assigning them tasks as defined in your configuration.

**Default Example**: The system will run with sample data for "DeepLearningAI" (Andrew Ng's company), creating a comprehensive lead profile and personalized outreach campaign. The output will be saved as a `report.md` file in the root folder.

**Available Commands**:
- `crewai run` - Execute the crew with default inputs
- `crewai train` - Train the crew for a specified number of iterations
- `crewai replay` - Replay execution from a specific task
- `crewai test` - Test the crew execution and return results

## Understanding Your Crew

The Customer Outreach Campaign Crew is composed of two specialized AI agents that work sequentially to deliver comprehensive outreach campaigns:

### Agents

1. **Sales Representative Agent**
   - **Role**: Identifies high-value leads matching your ideal customer profile
   - **Tools**: Directory reading, file reading, web search
   - **Task**: Lead profiling and analysis

2. **Lead Sales Representative Agent**
   - **Role**: Creates personalized, compelling communications for lead nurturing
   - **Tools**: Sentiment analysis, web search
   - **Task**: Personalized outreach campaign creation

### Tasks

1. **Lead Profiling Task**: Conducts in-depth analysis of target companies, focusing on key decision-makers, recent business developments, and potential needs
2. **Personalized Outreach Task**: Crafts targeted email campaigns based on lead insights, addressing specific milestones and business goals

### Tools

- **Sentiment Analysis Tool**: Ensures positive and engaging communication tone
- **Directory Read Tool**: Accesses local knowledge and preference files
- **File Read Tool**: Reads specific documents and context files
- **Serper Dev Tool**: Performs web searches for real-time company information

The crew uses a sequential process with memory enabled, allowing agents to build upon previous insights and maintain context throughout the campaign creation process.

## Customization Examples

### Modifying Input Parameters

Edit the `inputs` dictionary in `main.py` to target different companies:

```python
inputs = {
    "lead_name": "Your Target Company",
    "industry": "Technology Sector",
    "key_decision_maker": "CEO Name",
    "position": "Chief Executive Officer",
    "milestone": "recent funding round"
}
```

### Adding Custom Tools

Create new tools in the `tools/` directory and reference them in `crew.py`:

```python
@property
def your_custom_tool(self):
    return YourCustomTool()
```

### Knowledge Base

Add company-specific information or preferences in `knowledge/user_preference.txt` to provide context for your agents.

## Support

For support, questions, or feedback regarding the Customer Outreach Campaign Crew or crewAI:
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create powerful customer outreach campaigns together with the power and simplicity of crewAI.
