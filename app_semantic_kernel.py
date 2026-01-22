import asyncio
from typing import Annotated
from pydantic import BaseModel

from semantic_kernel import Kernel
from semantic_kernel.agents import ChatCompletionAgent
from semantic_kernel.connectors.ai.ollama import OllamaChatCompletion
from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior
from semantic_kernel.functions import kernel_function
from semantic_kernel.contents.chat_history import ChatHistory
from semantic_kernel.contents.utils.author_role import AuthorRole

# 1. Hardware Plugin
class HardwareInventoryPlugin:
    def __init__(self):
        self._inventory = {
            "Logitech MX Master 3S": 99.00,
            "Keychron Q1 Mechanical Keyboard": 199.00,
            "UltraWide 34-inch Monitor": 550.00
        }

    @kernel_function(description="Lists all computer accessories currently in stock.")
    def get_stock_list(self) -> str:
        return f"Current Inventory: {', '.join(self._inventory.keys())}"

    @kernel_function(description="Gets the price for a specific device.")
    def get_price(self, device_name: Annotated[str, "The exact product name."]) -> str:
        price = self._inventory.get(device_name)
        return str(price) if price else "Item not found."

async def main():
    ollama_service = OllamaChatCompletion(
        ai_model_id="llama3.2",
        host="http://localhost:11434"
    )

    kernel = Kernel()
    kernel.add_service(ollama_service)
    kernel.add_plugin(HardwareInventoryPlugin(), plugin_name="inventory")

    agent = ChatCompletionAgent(
        kernel=kernel,
        name="LocalManager",
        instructions="""
        You are a Sales Manager. 
        IMPORTANT: You do not know the inventory. 
        You MUST call 'inventory-get_stock_list' for every request to see what is available.
        Only after checking the list, call 'inventory-get_price' for the item.
        """,
        function_choice_behavior=FunctionChoiceBehavior.Auto()
    )

    history = ChatHistory()
    user_input = "How much for that clicky mechanical keyboard?"
    history.add_user_message(user_input)

    print(f"User: {user_input}\nQuerying Local Llama 3.2...")

    # The fix for the AttributeError and the ContentInitializationError
    # async for response in agent.invoke(history):
    #     # response is an AgentResponseItem. We need the actual message inside it.
    #     print(f"\nManager: {response.content}")
        
    #     # Add to history correctly by creating a new message content object
    #     history.add_message(response)

        # --- EXECUTION LOOP ---
    async for response in agent.invoke(history):
        # 1. Output the content to the console for the user
        if response.content:
            print(f"\nManager: {response.content}")
        
        # 2. Add the response to history SAFELY
        # We ensure it has a role and content before adding
        try:
            history.add_message(response)
        except Exception as e:
            # If the automatic addition fails (validation error), 
            # we manually wrap it as an Assistant message
            from semantic_kernel.contents import ChatMessageContent
            from semantic_kernel.contents.utils.author_role import AuthorRole
            
            history.add_message(
                ChatMessageContent(
                    role=AuthorRole.ASSISTANT, 
                    content=str(response.content),
                    items=response.items # Preserve any actual tool call items
                )
            )

if __name__ == "__main__":
    asyncio.run(main())