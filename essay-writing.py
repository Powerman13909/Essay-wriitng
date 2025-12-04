import os
from google import genai
from google.genai import types
import config_bias
from colorama import init, Fore, Style

init(autoreset=True)

client = genai.Client(api_key=config_bias.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role='user', parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
def get_essay_details():
    print(Fore.CYAN + '\n===========AI WRITING ASSISTANT================\n')
    topic = input(Fore.YELLOW + "What is the topic of your essay?")
    essay_type = input(Fore.YELLOW + "What type of essay are you writing?(eg:Argumentive,Expository, Descriptive, persuasive, analytiucal): ")
    print(Fore.GREEN + "\nSelect the required words count")
    print(Fore.RED + "1.300 words")
    print(Fore.BLUE + "2.900 words")
    print(Fore.RED + "3.1300 words")
    print(Fore.RED + "4.2000 words")
    word_count_choice = input(Fore.YELLOW + "Please enter the number corresponding to the choice: ")
    word_count_dict = {'1':'300','2':'900', "3":'1900', '4':'2000'}
    length = word_count_dict.get(word_count_choice, "300")
    target_audience = input("Who is the target audience for your essay? (e.g., High school students, College professors) ")
    specific_points = input("Do you have any specific points that must be included in the essay? ")
    stance = input("What is your stance on the topic? (e.g., For, Against, Neutral) ")
    references = input("Are there any sources, quotes, or references you’d like to include? ")
    writing_style = input("Do you have any preferences for writing style? (e.g., Formal, Conversational, Academic, Creative) ")
    outline_needed = input(Fore.YELLOW + "WOuld you like the AI to suggest an outline first? (Yes/No) ").lower()
    return {
        "topic": topic,
        "essay_type": essay_type,
        "length": length,
        "target_audience": target_audience,
        "specific_points": specific_points,
        "stance": stance,
        "references": references,
        "writing_style": writing_style,
        "outline_needed": outline_needed
    }
def generate_essay_content(details):

    temperature = float(input("Do you prefer a more creative and open-ended response (higher temp, e.g., 0.7) or a structured response (lower temp, e.g., 0.2)? Enter temperature value: "))
    introduction_prompt = f"Write an introduction for an {details['essay_type']} essay about {details['topic']} on the topic of {details['stance']}."
    introduction = generate_response(introduction_prompt, temperature)
    print("\n=== Generated Introduction ===")
    print(introduction)
    body_style = input("Would you like the AI to write the body step-by-step or generate a full draft? (Step-by-step/Full draft): ").lower()
    if body_style == "full draft":
        body_prompt = f"Write a detailed {details['essay_type']} essay about {details['topic']} with the stance of {details['stance']}."
        body = generate_response(body_prompt, temperature)
        print("\n=== Generated Full Body ===")
        print(body)
    else:
        body_step_prompt = f"Write step-by-step arguments for the essay on {details['topic']} with the stance of {details['stance']}. Provide evidence and reasoning for each step."
        body_step = generate_response(body_step_prompt, temperature)
        print("\n=== Generated Step-by-Step Body ===")
        print(body_step)
    conclusion_prompt = f"Write a conclusion for an {details['essay_type']} essay about {details['topic']} on the topic of {details['stance']}."
    conclusion = generate_response(conclusion_prompt, temperature)
    print("\n=== Generated Conclusion ===")
    print(conclusion)
def feeback_and_Refinement():
    satisfaction = input(Fore.YELLOW + "How satisfied are you with the generated content?(Rate from1 starst to 5 stars)")
    if satisfaction !="5":
        print(Fore.RED + "Please provide the feeback on how we can the improve the response ")
        feedback = input(Fore.YELLOW)
        print(Fore.CYAN + "Thank you for you feeback")
    else:
        print("\nThank you! The essay looks good.")
def run_activity():
    print(Fore.CYAN + "\nWelcom to AI writing assistant")      
    details = get_essay_details()
    generate_essay_content(details)
    feeback_and_Refinement()
if __name__ == "__main__":
    run_activity()
        

