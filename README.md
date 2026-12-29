# From Conversation to Record

*A Case Study of Evidence and Interpretation in an LLM-Assisted Child Language Diary*

What survives when a conversation becomes a diary entry? Over 159 days, one caregiver reported 306 occasions on which a child used a word or phrase. The study traces these observations across three copies of a Russian-language diary kept with Claude.

**242 of 306** observations had a provisional match in at least one copy. The diary preserved the full reported wording for 229 of these and linked 121 to observations from other days.

## What the copies preserved

Of 134 observations in the section summarised in copy B, 129 had a match in A or B. The table counts how often A or B preserved each detail documented in the reference copy C. One copy had to supply the entire detail.

| Detail | Preserved | Share |
| --- | ---: | ---: |
| Word sequence | 129/129 | 100.0% |
| Distinguishing circumstance | 70/106 | 66.0% |
| Content of the preceding question | 6/14 | 42.9% |

All 129 matches preserved the wording in C, but C itself contained the caregiver’s full wording in **120 of 129** cases. In 11 cases, A retained an interpretation even though the relevant circumstance or question could be found in neither A nor B.

## Run locally

Python 3.11 or later, standard library only.

```sh
python analysis.py
python -m unittest
```

The script calculates percentages from [aggregate counts](counts.json). The tests demonstrate the wording comparison on fictional examples. The original matches cannot be reconstructed from these counts. Conversations, diary entries and individual annotations remain private.
