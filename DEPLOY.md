# Deploy & Run Instructions

## Step 1 – Deploy the smart contract on Sepolia

1. Go to https://remix.ethereum.org
2. Create a new file → paste `contract/Crowdfunding.sol`
3. Compile: Solidity compiler tab → select `0.8.x` → Compile
4. Deploy:
   - Go to "Deploy & Run Transactions" tab
   - Environment: **Injected Provider – MetaMask**
   - Make sure MetaMask is on **Sepolia** testnet
   - Fill constructor args:
     - `_name`: "My Campaign"
     - `_description`: "A short description"
     - `_goalInEther`: 0.1   (goal in whole ETH)
     - `_durationDays`: 7
   - Click **Deploy** → confirm in MetaMask
5. Copy the deployed contract address from Remix

## Step 2 – Update app.py

Open `app.py` and replace:
```python
CONTRACT_ADDRESS = "0xYOUR_CONTRACT_ADDRESS_HERE"
```
with your actual address from Step 1.

## Step 3 – Run the Flask app

```bash
pip install flask
python app.py
```

Open http://localhost:5000 in your browser.

## Step 4 – Use the app

1. Click **Connect MetaMask** — it will auto-switch to Sepolia
2. Enter an ETH amount and click **Send ETH**
3. Approve the transaction in MetaMask
4. Watch the progress bar update live

## Get free Sepolia ETH (faucets)

- https://sepoliafaucet.com
- https://faucet.quicknode.com/ethereum/sepolia
- https://faucets.chain.link (connect wallet → select Sepolia)

## Features

| Feature | How it works |
|---------|-------------|
| Contribute | Sends real Sepolia ETH to the contract |
| Progress bar | Reads `totalRaised` / `goal` from chain |
| Time left | Reads `getTimeLeft()` from chain |
| Owner withdraw | Visible only to deployer once goal is met |
| Refund | Available if deadline passed and goal not met |
