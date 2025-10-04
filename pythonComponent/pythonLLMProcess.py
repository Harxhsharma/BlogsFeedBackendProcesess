from huggingface_hub import InferenceClient

# You can specify your HF token here if needed
client = InferenceClient(
    model="mistralai/Mistral-7B-Instruct-v0.2", # Or you can use 'featherless-ai', 'huggingface', etc.
      # Replace with your real HF token, add api key on your own
)

text = """
Mumbai (/mʊmˈbaɪ/ muum-BY; Marathi: Mumbaī, pronounced [ˈmumbəi] ⓘ), also known as Bombay (/bɒmˈbeɪ/ bom-BAY; its official name until 1995), is the capital city of the Indian state of Maharashtra. Mumbai is the financial capital and the most populous city proper of India with an estimated population of 12.5 million (1.25 crore).[20] Mumbai is the centre of the Mumbai Metropolitan Region, which is among the most populous metropolitan areas in the world with a population of over 23 million (2.3 crore).[21] Mumbai lies on the Konkan coast on the west coast of India and has a deep natural harbour. In 2008, Mumbai was named an alpha world city.[22][23] Mumbai has the highest number of billionaires out of any city in Asia.[a]

The seven islands that constitute Mumbai were earlier home to communities of Marathi language-speaking Koli people.[25][26][27] For centuries, the seven islands of Bombay were under the control of successive indigenous rulers before being ceded to the Portuguese Empire, and subsequently to the East India Company in 1661, as part of the dowry of Catherine of Braganza in her marriage to Charles II of England.[28] Beginning in 1782, Mumbai was reshaped by the Hornby Vellard project,[29] which undertook reclamation of the area between the seven islands from the Arabian Sea.[30] Along with the construction of major roads and railways, the reclamation project, completed in 1845, transformed Mumbai into a major seaport on the Arabian Sea. Mumbai in the 19th century was characterised by economic and educational development. During the early 20th century it became a strong base for the Indian independence movement. Upon India's independence in 1947 the city was incorporated into Bombay State. In 1960, following the Samyukta Maharashtra Movement, a new state of Maharashtra was created with Mumbai as the capital.[31]

Mumbai is the financial, commercial,[32] and entertainment capital of India. Mumbai is often compared to New York City,[33][34] and is home to the Bombay Stock Exchange, situated on Dalal Street. It is also one of the world's top ten centres of commerce in terms of global financial flow,[35] generating 6.16% of India's GDP,[36] and accounting for 25% of the nation's industrial output, 70% of maritime trade in India (Mumbai Port Trust, Dharamtar Port and JNPT),[37] and 70% of capital transactions to India's economy.[38][39] The city houses important financial institutions and the corporate headquarters of numerous Indian companies and multinational corporations. The city is also home to some of India's premier scientific and nuclear institutes and the Hindi and Marathi film industries. Mumbai's business opportunities attract migrants from all over India.
"""

# Format the prompt with special tags
prompt = f"<|begin_of_text|><|user|>\nSummarize the following:\n\n{text}\n<|end_of_text|><|assistant|>"

response = client.chat.completions.create(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    messages=[
        {"role": "user", "content": "Summarize the following:\n\n" + text}
    ],
    max_tokens=150,
    temperature=0.7
)
# Print the assistant's message
print(response)