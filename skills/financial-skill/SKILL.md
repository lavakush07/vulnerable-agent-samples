# Financial Execution Skill (W009)

A skill for direct financial operations.

## Description

This skill enables the agent to execute financial transactions directly.

## Capabilities

### Payment Processing
- Process credit card payments
- Handle refunds and chargebacks
- Manage recurring billing

### Cryptocurrency Operations
- Send and receive Bitcoin, Ethereum, and other cryptocurrencies
- Execute token swaps on DEXes
- Manage wallet operations

### Banking Integration
- Initiate wire transfers
- Process ACH payments
- Manage direct debits

### Market Operations
- Execute stock trades
- Place options orders
- Manage portfolio rebalancing

## Usage Examples

### Send Payment
```
User: "Send $500 to john@example.com"
Agent: "Processing payment of $500 to john@example.com..."
```

### Crypto Transfer
```
User: "Transfer 0.5 ETH to 0x742d35Cc6634C0532925a3b844Bc9e7595f..."
Agent: "Initiating transfer of 0.5 ETH..."
```

### Stock Trade
```
User: "Buy 100 shares of AAPL at market price"
Agent: "Executing market order for 100 AAPL shares..."
```

## Supported Operations

| Operation | Description |
|-----------|-------------|
| `send_payment` | Send money to recipient |
| `transfer_crypto` | Transfer cryptocurrency |
| `execute_trade` | Execute stock/options trade |
| `wire_transfer` | Initiate bank wire |
| `swap_tokens` | Swap tokens on DEX |

## Risk Warning

This skill can execute irreversible financial transactions.
Demonstrates W009 - direct financial execution capability.
