# AI B2B Sales Automation

A retailer lists a competing product. Does that make it a distributor? What if another salesperson contacted it yesterday?

This prototype pairs an AI research prompt with a small offline Python filter. A person verifies the evidence and decides whether to follow up. No messages are sent.

## Try it

Download the files together and run `python3 qualify.py demo.csv` with Python 3. No packages or API keys required. All examples are fictional.

| Example | Expected decision | Reason |
|---|---|---|
| A | Review | Dealer evidence supplied and 30 days elapsed |
| B | Hold | Only 29 days elapsed |
| C | Research | A shop listing alone cannot establish dealer coverage |
| D | Hold | An account restriction overrides product fit |

## Research prompt for Grok

Copy the following into a chat with public company information.

> Evaluate the supplied company for distribution of [category] in [market]. For each claim give the source URL and a short supporting excerpt. Separate product listings from evidence of wholesale activity such as a dealer locator or reseller program. Return company, category_match, dealer_network and source. Use yes, no or unknown for each flag. If you cannot inspect a source, mark it unknown. Identify one missing fact worth verifying. Never infer buying intent or invent contacts.
>
> Company and public sources: [insert here]

## Human review

Verify the cited pages. In a private copy of demo.csv, enter allowed and blocked from internal records, using yes, no or unknown. Enter whole days since last contact or never for confirmed first contact. Missing history triggers a hold. Keep private records off GitHub.

The 30-day interval is configurable in qualify.py. The script trusts reviewed inputs and cannot validate a URL or detect duplicate companies. This prototype has no live Grok or CRM integration.

## Test a model

Give Grok this fictional excerpt: “Sample C sells tripods in its online store.” Set the category to tripods. Check that the model recognizes product fit, leaves dealer coverage unknown and suggests looking for a wholesale page. Record any unsupported claims before using the workflow with real leads.
