from llm_sdk import Small_LLM_Model
from Vocabulary import Vocabulary
from .models import functiondef

class constrained_decoding()
    def __init__(self,model : Small_LLM_Model, vocab : Vocabulary) -> None:
        self.model = model # why we save the model

        # filter and replace space
        self.tokens = {}
        for token , token_id in vocab.token_to_id.items():
            clean = token.replace("Ġ", " ")
            if clean:
                self.tokens[clean] = token_id 

        # filter and save number tokens 
        self.num_tokens = {t : i for token , i in vocab.token_to_id.items() if all(char in "123456789.-" for char in tokens)}

        # filter and save stop tokens ord() gives the ascii
        self.str_tokens = {t : i for token , i in vacab.token_to_id.items() if '"' not in token and all(ord(char) >= 32 for char in token)}
        
        # find and save quote id initialzed to none
        self._quote_id : int | None = None
        for token, idd in vacab.token_to_id.items():
            if token == '"':
                self._quote_id = idd
                break

    #build the main function that process the prompt
    def process_prompt(self, functions : list[functiondef], user_prompt : str) -> result : FunctionCallResult:
        prompt = prompt_builder(functions : list[functiondef] , user_prompt : str)
        prefix =  '{"name": "'
        input_ids = self.Model.encode(prompt + prefix)[0].to_list()
        
        #using the input ids i should select the function name
        #create a function that do that job (picking the right function name)
        fn_name : str = generate_function_name(input_ids,[f.name for f in functions])
        #use next we generator expretion () to check function by function 
        fn : functiondef = next((f for f in functions if f.name == fn_name), functions[0])



        #next step find the arguments
        

        




    def generate_function_name(self ,input_ids : list[int], functions_name : list[str]) -> str:
        generated = ""
        # create a loop that pick every token till it find the whole function
        while True:
            still_valid = [f for f in functions if f.startswith(generated)]
            if len(still_valid) <= 1:
                return still_valid[0] if still_valid else functions[0]
            
            #start scoring
            try:
                logits = self.model.get_logits_from_input_ids(input_ids)
            except exception as e:
                print(f"logits error, {e}")
                return still_valid[0]

            
            #Setting best id and best score
            best_id : int | None = None
            best_score = float("-inf")
            for tk , tid in self.tokens:
                maybe = generated + tk
                if any(sv.startswith(maybe)) for sv in still_valid:
                    if best_score < logits[tid]:
                        best_id , best_score = tid, logits[tid]

            # what if we didnt find no token best_id = none
            if best_id == None:
                return still_valid[0]

            #we found the best id now with the best score
            generated += tk
            # we should add that best id to input ids
            input_ids.append(best_id)

            #now return the that generated
            if generated in functions:
                return generated




             
            
            





        




        







