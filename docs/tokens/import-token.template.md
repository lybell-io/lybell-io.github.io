# Import {{symbol}}

**{{symbol}}** is Graphchain's {{standard}} token on {{network}}.

Graphchain is building its own blockchain (graphchain) network, with mainnet planned for 2027. {{symbol}} is an interim release on Ethereum for the development time. It will be 1:1 with the native token, but it is not the native token of the Graphchain network. See [Tokens](tokens.md) for the Graphchain network's token model.

!!! warning "Use only the official contract address"
    The only official {{symbol}} contract is the one on this page. Other tokens can use the same name or symbol. Always check the contract address before you import, buy or receive {{symbol}}.

    Graphchain will **never** ask for your seed phrase (recovery phrase) or private keys, and will never message you first. Importing a token only adds it to your wallet's display: it costs no gas and does not need you to approve, sign or send a transaction.

## Token details

| Detail | Value |
|---|---|
| Token name | {{name}} |
| Symbol | {{symbol}} |
| Standard | {{standard}} |
| Network | {{network}} (chain ID {{chain_id}}) |
| Decimals | {{decimals}} |
| Deployed | {{deployment_date}} |
| Initially minted | {{initially_minted}} {{symbol}} |

## Contract address

```text
{{contract_address}}
```

Use the copy button on the right of the box to copy the full address. View the token on the official block explorer, Etherscan: [{{symbol}} on Etherscan]({{explorer_url}}). Check that the address shown on Etherscan matches the one above exactly.

## Add {{symbol}} to MetaMask

1. Open MetaMask and make sure the selected network is **{{network}}**. If it shows another network, open the network menu (top left) and choose **{{network}}**.
2. On the **Tokens** tab, choose **Import tokens** (in some versions, the **+** button or the menu next to the token list).
3. Choose **Custom token** and paste the contract address: `{{contract_address}}`
4. MetaMask fills in the details from the contract. Check that they show symbol **{{symbol}}** and **{{decimals}}** decimals. If they do not, stop: the address is wrong.
5. Choose **Next**, then **Import**.

## Other Ethereum wallets

Most Ethereum wallets have an *Import token*, *Add custom token* or *Manage tokens* option. Select **{{network}}**, paste the contract address above, and check that the wallet shows symbol **{{symbol}}** and **{{decimals}}** decimals before confirming.
