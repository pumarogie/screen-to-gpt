import base64
import io
import json
import os
import sys

import pyperclip
import requests
from dotenv import load_dotenv
from mss import mss
from openai import OpenAI
from PIL import Image

load_dotenv()
MATHPIX_APP_ID = os.environ["MATHPIX_APP_ID"]
MATHPIX_APP_KEY = os.environ["MATHPIX_APP_KEY"]
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
PATH_TO_THIS_REPOSITORY = os.path.dirname(os.path.abspath(__file__))

class TextExtractor:
    def __init__(self, app_id: str, app_key: str):
        self.app_id = app_id
        self.app_key = app_key

    def get_text(self) -> str:
        with mss() as sct:
            capture = sct.grab(sct.monitors[0])
            image = Image.frombytes("RGB", capture.size, capture.rgb)
        with io.BytesIO() as buffer:
            image.save(buffer, format="PNG")
            image_base64 = base64.b64encode(buffer.getvalue()).decode("ascii")

        headers = {
            "app_id": self.app_id,
            "app_key": self.app_key,
            "Content-type": "application/json",
        }

        data = json.dumps(
            {"src": "data:image/png;base64," + image_base64, "formats": ["text"]}
        )

        response = requests.post(
            "https://api.mathpix.com/v3/text", headers=headers, data=data, timeout=30
        )
        response.raise_for_status()
        result = response.json()
        text = result.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError("No text recognized in the screenshot")
        return text


class OpenAiService:

    def main(self, prompt, text: str):
        client = OpenAI(api_key=OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": text},
            ],
        )
        return response.choices[0].message.content

    def format_response(self, response: str):
        result = []
        if "-!-" in response:
            keep = False
            for line in response.split("\n"):
                if line.startswith("-!-"):
                    keep = True
                elif keep:
                    result.append(line)
        else:
            for line in response.split("\n"):
                if line.startswith("```"):
                    continue
                else:
                    result.append(line)
        return "\n".join(result)


if __name__ == "__main__":
    prompt_name = sys.stdin.readline()
    prompt_name = prompt_name.replace("\n", "").replace(" ", "")
    if prompt_name not in {"code-prompt", "task-prompt"}:
        sys.exit("Choose code-prompt or task-prompt")
    if not all(key.strip() for key in (MATHPIX_APP_ID, MATHPIX_APP_KEY, OPENAI_API_KEY)):
        sys.exit("Configure Mathpix and OpenAI credentials before capturing the screen")
    with open(f"{PATH_TO_THIS_REPOSITORY}/prompts/{prompt_name}") as prompt_file:
        prompt = prompt_file.read()
        text_extractor = TextExtractor(
            app_id=MATHPIX_APP_ID,
            app_key=MATHPIX_APP_KEY,
        )
        text = text_extractor.get_text()

        openai_service = OpenAiService()
        response = openai_service.main(prompt, text)
        pyperclip.copy(response)
        print(response)
