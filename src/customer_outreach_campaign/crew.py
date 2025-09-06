from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import DirectoryReadTool, FileReadTool, SerperDevTool
from .tools.sentiment_analysis_tool import SentimentAnalysisTool
from crewai import LLM
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class CustomerOutreachCampaign():
    """CustomerOutreachCampaign crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Define tools as properties so they can be referenced in YAML
    @property
    def sentiment_analysis_tool(self):
        return SentimentAnalysisTool()

    @property
    def directory_read_tool(self):
        return DirectoryReadTool()

    @property
    def file_read_tool(self):
        return FileReadTool()

    @property
    def search_tool(self):
        return SerperDevTool()

    llm = LLM(
        model="ollama/deepseek-r1",
        base_url="http://localhost:11434",
        temperature=0,
    )

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def sales_rep_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['sales_rep_agent'],
            llm=self.llm
        )

    @agent
    def lead_sales_rep_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['lead_sales_rep_agent'],
            llm=self.llm
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def lead_profiling_task(self) -> Task:
        return Task(
            config=self.tasks_config['lead_profiling_task'],
            tools=[self.directory_read_tool, self.file_read_tool, self.search_tool],
            agent=self.sales_rep_agent(),
        )

    @task
    def personalized_outreach_task(self) -> Task:
        return Task(
            config=self.tasks_config['personalized_outreach_task'],
            tools=[self.sentiment_analysis_tool, self.search_tool],
            agent=self.lead_sales_rep_agent(),
        )

    @crew
    def crew(self) -> Crew:
        """Creates the CustomerOutreachCampaign crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            memory=True
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
