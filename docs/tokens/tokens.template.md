# Tokens

The total amount of tokens created follows a schedule over the first {{schedule_years}} years, with a maximum of `2^{{{total_supply_exponent}}} = {{total_supply}}` native Graphchain tokens created by the end of year {{schedule_years}}.

!!! info "GRAPHC on Ethereum"
    GRAPHC is an interim ERC-20 release on Ethereum while the Graphchain network is being built. It will be 1:1 with the native token, but it is not the native token itself. To add it to your wallet, see [Import GRAPHC](import-token.md).

## Allocation

{{allocation_table}}

There is no pre-mine. The large majority of tokens ({{validators_percent}}%) can only be created through participation in the validation effort.

## Validator Rewards

The {{validators_percent}}% validator allocation (`{{validators_tokens}}` tokens) is issued over {{schedule_years}} years. There is slightly more weighting to the early years of the validation effort, applied to the validator allocation:

{{weighting_list}}

## Development Allocation
At launch, {{launch_percent}}% of the total token supply (`{{launch_tokens}}` tokens) is allocated to contributors who have supported the development so far:

{{launch_list}}

An additional {{network_percent}}% of the total supply (`{{network_tokens}}` tokens) is allocated on an ongoing basis by the Graphchain Network to support builders and network development:

{{network_release_list}}

## Inflation

After the first {{schedule_years}} years, the system is designed to implement an annual inflation schedule, through the validation effort, of `{{inflation_percent}}%`. The additional tokens are calculated as `TOTAL_TOKENS * {{inflation_rate}}` at each anniversary, rounded to whole tokens. These tokens are distributed and minable over the year. *NOTE: {{schedule_years}} years is a long time to project into the future, and the inflation rate is subject to confirmation at the time of implementation.*

!!! note "Supersedes the whitepaper"
    This inflation schedule supersedes section II.5 (*Inflationary measures*) of the [whitepaper](https://graphchain.org/assets/wp.pdf) (v0.8, January 2024).

### Why Inflationary?

Many popular blockchain systems are inflationary as more tokens are produced at each validation effort.
A low, fixed inflation schedule incentivizes validators to remain active and encourages the continued use of the system. It also provides an incentive to later adopters. Keeping the inflation schedule low strikes a fair balance between those that participated in the early system and new adopters.

The table below outlines the total supply and the tokens added in each year after the initial {{schedule_years}}-year issuance period, under the {{inflation_percent}}% inflation schedule. Monthly and fortnightly figures are averages (the year's tokens divided by {{months}} and {{fortnights}}); the actual amounts are whole tokens that add up exactly to the yearly figure.

{{inflation_table}}

## Fixed Charitable Allocation
From the start of the second year, validators may opt to turn on an automatic charitable donation on each validation effort, where validation rewards are automatically distributed to verified charitable network addresses.

## Token Allocation Over {{schedule_years_word}} Years

{{schedule_table}}
