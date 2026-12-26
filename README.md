# Private Intelligence

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Customer-owned local AI infrastructure

Two people open the same invoice at the same time. Both can read it correctly. Only one draft should land in the review queue.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Private-Intelligence-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Private-Intelligence-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/local-ai.md)

![One request — Drafts reserved / 1](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Start with the ordinary case. Send the same invoice twice, change its total, then interrupt the write. An uncertain outcome stays pending until a person reconciles it.

![Changed amount — Review needed](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| One request | Drafts reserved / 1 |
| Repeated arrival | Drafts reserved / 1 |
| Changed amount | Review needed |
| Interrupted write | Review needed |
| Other vendor | Drafts reserved / 2 |
| Unknown sender | Review needed |
| Bad sum | Review needed |

The exercise uses an in-memory SQLite database and fictional invoice amounts in cents. It simulates sequential arrivals at one unique constraint. It neither connects to accounting software nor issues payments.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "requests": [
    [
      "Oak",
      "D32",
      [
        900,
        200
      ],
      1100,
      true
    ]
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## What a pilot has to earn

A customer-owned workflow begins with a task a person already performs. For an invoice, the useful output is a reconciled draft or a specific exception the reviewer can resolve. I count the time spent checking, fixing and falling back to the original process. Ignoring that time makes even a poor prototype look fast.

## The two-worker test

Reading the document and deciding whether to create a draft are separate operations. Both readers can parse the same amount correctly. The point of contention is the right to create a record. A single reservation for the invoice identity makes the second attempt observable before it can create another draft. An interrupted write needs reconciliation before anyone retries.

An offline comparison used eight routine items and four boundary cases per arm. The baseline cost 88 human minutes. The candidate cost 47, including eight minutes of review and seven of fallback. Seven routine outputs were usable on the first pass. The eighth still needed help. These were fictional tasks, so the difference is a measurement example, never a customer savings estimate.

| Component | What to check |
| --- | --- |
| **Intake** | Check the sender, invoice identity and arithmetic before reserving a draft. |
| **Exception handling** | Hold unknown write outcomes for reconciliation. Route incomplete documents to a person. |
| **Commissioning** | Repeat an ordinary case, a duplicate and a restore with the workflow owner present. |

## Handoff standard

The owner needs to reproduce the baseline, inspect the exceptions, stop processing and restore the earlier workflow. A wrong document revision, a request outside the user’s access and an invoice already reserved belong in the trial alongside ordinary examples.
