from factory import LLM


class ocr_check:
    def __init__(self,client):
        self.client=client
        
    def ocr_local(self,path):

        uploaded_pdf = self.client.files.upload(
        file={
            "file_name": path,
            "content": open(path, "rb"),
        },
        purpose="ocr")  

        signed_url = self.client.files.get_signed_url(file_id=uploaded_pdf.id)
        ocr_response = self.client.ocr.process(
            model="mistral-ocr-latest",
            document={
                "type": "document_url",
                "document_url": signed_url.url,
            }
        )
        return ocr_response

    def ocr_url(self,url):
        ocr_response = self.client.ocr.process(
            model="mistral-ocr-latest",
            document={
                "type": "document_url",
                "document_url": url
            },
            include_image_base64=True
        )
        return ocr_response

    def ocr_image(self,url):
        ocr_response = self.client.ocr.process(
        model="mistral-ocr-latest",
        document={
            "type": "image_url",
            "image_url": url
        })
        return ocr_response

    def response_parser(self,data):
        big=[]
        l=data.pages
        for i in l:
            big.append(i.markdown)
        ans=""
        for i in big:
            ans+=i
        return ans


class Parser(ocr_check):
    def __init__(self,env_path):
        self.llm_obj=LLM(env_path)
        client=self.llm_obj.mistral_client
        super().__init__(client)
        
    def parse_invoice(self,path):
        if(path.endswith(".pdf") or path.endswith(".png") or path.endswith(".jpg") or path.endswith(".jpeg")):
            ocr_response=self.ocr_local(path)
        else:
            ocr_response=self.ocr_url(path)
        return self.response_parser(ocr_response)
        
    
    def generate_json(self,path):
        data=self.parse_invoice(path)
        with open("prompt.md", "r") as file:
            prompt = file.read()
        prompt=prompt+data
        ans=self.llm_obj.get_openai_response(prompt)
        return ans



"""
-----------------------------SAMPLE USAGE-----------------------------------------------------------
"""
o=Parser("/home/chandrahaas/codes/SaarathiFinance/DocumentParser/.env")#enter the path to the the env file
ans=o.generate_json("/home/chandrahaas/codes/SaarathiFinance/testProj/Screenshot from 2025-09-03 18-55-12.png")#enter the path to the the image file
print(ans)
    