# Autonomous NetOps Agent 🤖

A tool-driven automation suite designed to be operated by a Gemini-based CLI.

## 🚀 Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Inventory**:
   Edit `inventory.yaml` to add your routers/switches.

3. **Initialize the AI**:
   Provide the contents of `system_prompt.md` to your `geminicli` as a **System Instruction**. 

   *Note: Depending on your CLI version, you can usually do this by:*
   - Copy-pasting the text into the `system_prompt` field.
   - Using a flag: `geminicli --system "$(cat system_prompt.md)"`
   - Or referencing the file in your config.

---

## 🕹️ Working with the AI

Once the AI is primed with the system prompt, you can give it natural language commands. **You do not need to run Python yourself.**

### Example Commands for your AI:
- *"Check the BGP status on core-mikrotik and tell me if any peers are down."*
- *"We solved an OSPF issue yesterday. Search my memory to find out what the fix was."*
- *"Go to the edge-cisco and set the description of ether1 to 'ISP-BACKBONE'."*
- *"I'm getting an error 'BGP state Active' on Huawei. Search the web for common causes."*

---

## ⚠️ Safety Logic
When the AI decides to make a change, the script will pause and ask **you** in the terminal:
`[DANGER] AI is requesting a configuration change. Allow? (y/n):`

Type `y` to execute or `n` to abort.
