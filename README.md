# Screen to GPT for Alfred

Capture the desktop, extract text with Mathpix and send the text to OpenAI with a selected prompt. The workflow prints the response and copies it to the clipboard.

**Privacy**  The capture includes all monitors and is encoded in memory before upload. Close sensitive windows before running it. Both services may charge for requests.

## Run locally

```sh
git clone https://github.com/pumarogie/screen-to-gpt.git
cd screen-to-gpt
python3 -m venv venv
./venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

Fill in `MATHPIX_APP_ID`, `MATHPIX_APP_KEY` and `OPENAI_API_KEY` in the private `.env` file. The OpenAI account needs access to the configured model. Grant screen recording permission to the host app when macOS prompts you.

Test with a non-sensitive desktop using `./run.sh task-prompt` or `./run.sh code-prompt`. The prompt files live in [prompts](prompts).

## Connect Alfred

Import `screen-to-gpt.alfredworkflow` in Alfred 5 with Powerpack. In the workflow editor, update the external script path to the absolute path of this checkout’s `run.sh`. The bundled workflow contains the original developer’s path. Run the workflow and check the clipboard.
