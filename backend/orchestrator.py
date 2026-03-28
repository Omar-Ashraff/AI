from agents.ingestion_agent import IngestionAgent
from agents.analytics_agent import AnalyticsAgent
from agents.persona_agent import PersonaAgent
from agents.channel_agent import ChannelAgent
from agents.strategy_agent import StrategyAgent
from agents.campaign_agent import CampaignAgent


class EstateMindSystem:

    def __init__(self):

        self.ingestion = IngestionAgent()
        self.analytics = AnalyticsAgent()
        self.persona = PersonaAgent()
        self.channel = ChannelAgent()
        self.strategy = StrategyAgent()
        self.campaign = CampaignAgent()


    def run(self, file_path):

        df = self.ingestion.run(file_path)

        df = self.analytics.run(df)

        persona_data = self.persona.run(df)

        channel_data = self.channel.run(df)

        strategy = self.strategy.run(persona_data, channel_data)

        campaign_plan = self.campaign.run(strategy)

        return {
            "persona_analysis": persona_data,
            "channel_analysis": channel_data,
            "strategy": strategy,
            "campaign_plan": campaign_plan
        }