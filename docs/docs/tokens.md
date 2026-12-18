<!-- GENERATED FILE: do not edit. Change docs/tokens/tokens.yml or docs/tokens/tokens.template.md, then run docs/tokens/build_tokens.py -->
# Tokens

The total amount of tokens created follows a schedule over the first 6 years, with a maximum of `2^{28} = 268,435,456` native Graphchain tokens created by the end of year 6.

!!! info "GRAPHC on Ethereum"
    GRAPHC is an interim ERC-20 release on Ethereum while the Graphchain network is being built. It will be 1:1 with the native token, but it is not the native token itself. To add it to your wallet, see [Import GRAPHC](import-token.md).

## Allocation

| Allocation | Percentage | Tokens |
|---|--:|--:|
| Initial investors | 6.5% | 17,448,305 |
| Initial developers | 3.5% | 9,395,241 |
| Network development | 7% | 18,790,482 |
| Validator rewards | 83% | 222,801,428 |
| **Total** | **100%** | **268,435,456** |

There is no pre-mine. The large majority of tokens (83%) can only be created through participation in the validation effort.

## Validator Rewards

The 83% validator allocation (`222,801,428` tokens) is issued over 6 years. There is slightly more weighting to the early years of the validation effort, applied to the validator allocation:

- Year 1 (+10%): `40,846,929`
- Year 2 (+5%): `38,990,250`
- Year 3 (0%): `37,133,571`
- Year 4 (0%): `37,133,571`
- Year 5 (−5%): `35,276,893`
- Year 6 (−10%): `33,420,214`

## Development Allocation
At launch, 10% of the total token supply (`26,843,546` tokens) is allocated to contributors who have supported the development so far:

* 6.5% (`17,448,305`): Initial investors
* 3.5% (`9,395,241`): Initial developers

An additional 7% of the total supply (`18,790,482` tokens) is allocated on an ongoing basis by the Graphchain Network to support builders and network development:

* Year 1: 2% of the total supply (`5,368,709`) becomes available.
* Year 2: An additional 3% of the total supply (`8,053,064`) becomes available.
* Year 3: A final 2% of the total supply (`5,368,709`) becomes available.

## Inflation

After the first 6 years, the system is designed to implement an annual inflation schedule, through the validation effort, of `3%`. The additional tokens are calculated as `TOTAL_TOKENS * 0.03` at each anniversary, rounded to whole tokens. These tokens are distributed and minable over the year. *NOTE: 6 years is a long time to project into the future, and the inflation rate is subject to confirmation at the time of implementation.*

!!! note "Supersedes the whitepaper"
    This inflation schedule supersedes section II.5 (*Inflationary measures*) of the [whitepaper](https://graphchain.org/assets/wp.pdf) (v0.8, January 2024).

### Why Inflationary?

Many popular blockchain systems are inflationary as more tokens are produced at each validation effort.
A low, fixed inflation schedule incentivizes validators to remain active and encourages the continued use of the system. It also provides an incentive to later adopters. Keeping the inflation schedule low strikes a fair balance between those that participated in the early system and new adopters.

The table below outlines the total supply and the tokens added in each year after the initial 6-year issuance period, under the 3% inflation schedule. Monthly and fortnightly figures are averages (the year's tokens divided by 12 and 26); the actual amounts are whole tokens that add up exactly to the yearly figure.

|  | Year 7 | Year 8 | Year 9 | Year 10 | Year 11 | Year 12 |
|---|--:|--:|--:|--:|--:|--:|
| Total supply (end of year) | 276,488,520 | 284,783,176 | 293,326,671 | 302,126,471 | 311,190,265 | 320,525,973 |
| Tokens added per year | 8,053,064 | 8,294,656 | 8,543,495 | 8,799,800 | 9,063,794 | 9,335,708 |
| Per month (avg., 12/yr) | 671,088.67 | 691,221.33 | 711,957.92 | 733,316.67 | 755,316.17 | 777,975.67 |
| Per fortnight (avg., 26/yr) | 309,733.23 | 319,025.23 | 328,595.96 | 338,453.85 | 348,607.46 | 359,065.69 |

## Fixed Charitable Allocation
From the start of the second year, validators may opt to turn on an automatic charitable donation on each validation effort, where validation rewards are automatically distributed to verified charitable network addresses.

## Token Allocation Over Six Years

|  | Year 1 (+10%) | Year 2 (+5%) | Year 3 (0%) | Year 4 (0%) | Year 5 (−5%) | Year 6 (−10%) | Total |
|---|--:|--:|--:|--:|--:|--:|--:|
| Initial investors | 17,448,305 | 0 | 0 | 0 | 0 | 0 | 17,448,305 |
| Initial developers | 9,395,241 | 0 | 0 | 0 | 0 | 0 | 9,395,241 |
| Network development | 5,368,709 | 8,053,064 | 5,368,709 | 0 | 0 | 0 | 18,790,482 |
| Validator rewards | 40,846,929 | 38,990,250 | 37,133,571 | 37,133,571 | 35,276,893 | 33,420,214 | 222,801,428 |
| **Total** | **73,059,184** | **47,043,314** | **42,502,280** | **37,133,571** | **35,276,893** | **33,420,214** | **268,435,456** |
