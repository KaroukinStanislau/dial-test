import asyncio

from task.clients.client import DialClient
from task.clients.custom_client import CustomDialClient
from task.constants import DEFAULT_SYSTEM_PROMPT
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role


async def start(stream: bool) -> None:
    # 1.1. Create DialClient
    #    - deployment_name: available gpt model. Sample: `gpt-4o`
    #      (you can get available deployment_name via https://ai-proxy.lab.epam.com/openai/models
    #       you can import Postman collection to make a request, file in the project root `dial-basics.postman_collection.json`
    #       don't forget to add your API_KEY)
    # 1.2. Create CustomDialClient
    # 2. Create Conversation object
    # 3. Get System prompt from console or use default -> constants.DEFAULT_SYSTEM_PROMPT and add to conversation
    #    messages. To do that use the `input()` function
    # 4. Use infinite cycle (while True) and get yser message from console
    # 5. If user message is `exit` then stop the loop
    # 6. Add user message to conversation history (role 'user')
    # 7. If `stream` param is true -> call DialClient#get_completion()
    #    else -> call DialClient#stream_completion()
    # 8. Add generated message to history
    # 9. Test it with DialClient and CustomDialClient
    # 10. In CustomDialClient add print of whole request and response to see what you send and what you get in response
    
    # 1.1 & 1.2 Create clients
    client = DialClient(deployment_name="gpt-4o")
    # Uncomment the following line to use CustomDialClient instead:
    # client = CustomDialClient(deployment_name="gpt-4o")
    
    # 2. Create Conversation object
    conversation = Conversation()
    
    # 3. Get system prompt from console or use default
    print("Enter system prompt (or press Enter to use default):")
    system_prompt_input = input().strip()
    system_prompt = system_prompt_input if system_prompt_input else DEFAULT_SYSTEM_PROMPT
    conversation.add_message(Message(role=Role.SYSTEM, content=system_prompt))
    print(f"System prompt set: {system_prompt}\n")
    
    # 4. Infinite loop to get user messages
    while True:
        try:
            user_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            print()
            break
        
        # 5. If user types 'exit', stop the loop
        if user_input.strip().lower() == "exit":
            print("Goodbye!")
            break
        
        # 6. Add user message to conversation history
        conversation.add_message(Message(role=Role.USER, content=user_input))
        
        # 7. Call appropriate completion method based on stream parameter
        try:
            print("AI: ", end='' if stream else '')
            if stream:
                ai_message = await client.stream_completion(conversation.messages)
            else:
                ai_message = client.get_completion(conversation.messages)
            
            # 8. Add generated message to history
            conversation.add_message(ai_message)
            print()
        except KeyboardInterrupt:
            print("\n\nInterrupted. Type 'exit' to quit or continue chatting.")
            continue


if __name__ == "__main__":
    try:
        asyncio.run(start(True))
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
    except Exception as e:
        if str(e):
            print(f"\n\nError: {e}")
        else:
            print("\n\nGoodbye!")
