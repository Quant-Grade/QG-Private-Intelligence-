# Private Intelligence

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Local AI design

I start a local AI pilot by asking the person who owns the process what happens when two people handle the same document. An excellent extraction can still leave the business with two payable drafts.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Private-Intelligence-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Private-Intelligence-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/local-ai.md)

## Two workers, one invoice

The workflow gives the reviewer a concrete decision. Reuse the existing draft, stop on changed evidence or investigate an interrupted write. Keeping data local still leaves the designer responsible for recovery and human review.

![Document → Identity → Reservation → Review. Same invoice ID. Amount changed. Hold for review.](docs/decision.svg)

**Pilot design and synthetic workflow study · no client data.** The SQLite exercise runs one arrival at a time. It tests a reservation rule without real documents, an AI service or concurrent writers.

A customer-owned workflow begins with a task a person already performs. For an invoice, the useful output is a reconciled draft or a specific exception the reviewer can resolve. I count the time spent checking, fixing and falling back to the original process. Ignoring that time makes even a poor prototype look fast.

## The two-worker test

Reading the document and deciding whether to create a draft are separate operations. Both readers can parse the same amount correctly. The point of contention is the right to create a record. A single reservation for the invoice identity makes the second attempt observable before it can create another draft. An interrupted write needs reconciliation before anyone retries.

An offline comparison used eight routine items and four boundary cases per arm. The baseline cost 88 human minutes. The candidate cost 47, including eight minutes of review and seven of fallback. Seven routine outputs were usable on the first pass. The eighth still needed help. These were fictional tasks, so the difference is a measurement example, never a customer savings estimate.

<details>
<summary>Inspect the responsibilities</summary>

- **Intake** · Check the sender, invoice identity and arithmetic before reserving a draft.
- **Exception handling** · Hold unknown write outcomes for reconciliation. Route incomplete documents to a person.
- **Commissioning** · Repeat an ordinary case, a duplicate and a restore with the workflow owner present.

</details>

## Handoff standard

The owner needs to reproduce the baseline, inspect the exceptions, stop processing and restore the earlier workflow. A wrong document revision, a request outside the user’s access and an invoice already reserved belong in the trial alongside ordinary examples.

## Interrupt a reservation

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![One request — Drafts reserved / 1](art/first.svg)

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

**Look closer.** Try two documents with the same identifier and total but different line items. A check limited to identity and amount cannot distinguish them. A pilot needs an agreed rule for revisions before real documents enter it.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Mission Kernel approaches the same retry problem through task receipts and independent acceptance.

**Continue to [Mission Kernel](https://github.com/Quant-Grade/QG-Mission-Kernel-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
