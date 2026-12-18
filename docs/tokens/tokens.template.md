
The total amount of tokens created follows a linear schedule over the first {{schedule_years}} years, with a maximum of `2^{{{total_supply_exponent}}} = {{total_supply_int}}` tokens created by the end of year {{schedule_years}}. There is slightly more weighting to the early years validation effort, with:

{{weighting_list}}

After the first {{schedule_years}} years, the system is designed to implement an annual inflation schedule, through the validation effort, of `{{inflation_percent}}%`. The additional tokens are calculated as `TOTAL_TOKENS * {{inflation_rate}}` at each anniversary. These tokens are distributed and minable over the year. *NOTE: {{schedule_years}} years is a long time to project into the future, and it may be that the inflationary schedule is slightly different at the time of implementation.*

## Why Inflationary?

Many popular blockchain systems are inflationary as more tokens are produced at each validation effort.
A low, fixed inflation schedule incentivizes validators to remain active and encourages the continued use of the system. It also provides an incentive to later adopters. Keeping the inflation schedule low strikes a fair balance between those that participated in the early system and new adopters.

The table below outlines the total tokens created and distributed at each year after the initial {{schedule_years}}-year issuance period. The annual, monthly, and fortnightly breakdowns illustrate how tokens are added over time under the {{inflation_percent}}% inflation schedule.

{{inflation_table}}

## Development allocation
{{validators_percent}}% of the total token supply is allocated through validation efforts. There is no pre-mine; however, an initial allocation is set aside for contributors who have supported the development so far.

At launch, {{development_percent}}% of the total token supply is allocated as follows:

* {{initial_investors_percent}}%: Initial investors
* {{initial_developers_percent}}%: Initial developers

An additional {{network_percent}}% of the total supply is allocated on an ongoing basis by the Graphchain Network to support builders and network development:

{{network_release_list}}

## Fixed Charitable Allocation
From the start of the second year, validators may opt to turn on an automatic charitable donation on each validation effort, where validation rewards are automatically distributed to verified charitable network addresses.

## Full Token Schedule Breakdown

{{breakdown_table}}

### Token Allocation Over {{schedule_years_word}} Years

{{allocation_table}}
