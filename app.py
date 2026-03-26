from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

CONTRACT_ADDRESS = "0x56F6ec06B5614E48A1685CE27C540cBE309D1D64"

CONTRACT_ABI = [
    {
        "inputs": [
            {"internalType": "string", "name": "_name", "type": "string"},
            {"internalType": "string", "name": "_description", "type": "string"},
            {"internalType": "uint256", "name": "_goalInEther", "type": "uint256"},
            {"internalType": "uint256", "name": "_durationDays", "type": "uint256"}
        ],
        "stateMutability": "nonpayable",
        "type": "constructor"
    },
    {
        "inputs": [], "name": "campaignName",
        "outputs": [{"internalType": "string", "name": "", "type": "string"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "description",
        "outputs": [{"internalType": "string", "name": "", "type": "string"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "goal",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "totalRaised",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "deadline",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "owner",
        "outputs": [{"internalType": "address", "name": "", "type": "address"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "withdrawn",
        "outputs": [{"internalType": "bool", "name": "", "type": "bool"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "contribute",
        "outputs": [], "stateMutability": "payable", "type": "function"
    },
    {
        "inputs": [], "name": "withdraw",
        "outputs": [], "stateMutability": "nonpayable", "type": "function"
    },
    {
        "inputs": [], "name": "refund",
        "outputs": [], "stateMutability": "nonpayable", "type": "function"
    },
    {
        "inputs": [], "name": "getTimeLeft",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [], "name": "isActive",
        "outputs": [{"internalType": "bool", "name": "", "type": "bool"}],
        "stateMutability": "view", "type": "function"
    },
    {
        "inputs": [{"internalType": "address", "name": "", "type": "address"}],
        "name": "contributions",
        "outputs": [{"internalType": "uint256", "name": "", "type": "uint256"}],
        "stateMutability": "view", "type": "function"
    }
]


@app.route("/")
def index():
    return render_template(
        "index.html",
        contract_address=CONTRACT_ADDRESS,
        contract_abi=json.dumps(CONTRACT_ABI),
    )


if __name__ == "__main__":
    app.run(debug=True)
