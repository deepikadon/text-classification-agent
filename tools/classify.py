from pydantic_ai import Agent

def register_classification_tools(agent: Agent) -> None:

    @agent.tool_plain
    def detect_spam(text: str) -> str:
        """
        Detect whether a text is spam or not.
        Returns: 'spam' or 'not spam'
        """
        spam_keywords = ["win", "free", "prize", "money", "click here", "offer"]

        text_lower = text.lower()
        for word in spam_keywords:
            if word in text_lower:
                return "spam"
        
        return "not spam"

    @agent.tool_plain
    def analyze_sentiment(text: str) -> str:
        """
        Analyze sentiment of text.
        Returns: 'positive', 'negative', or 'neutral'
        """
        positive_words = ["happy", "good", "great", "awesome", "love"]
        negative_words = ["sad", "bad", "terrible", "hate", "angry"]

        text_lower = text.lower()

        pos = sum(word in text_lower for word in positive_words)
        neg = sum(word in text_lower for word in negative_words)

        if pos > neg:
            return "positive"
        elif neg > pos:
            return "negative"
        else:
            return "neutral"