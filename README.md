# Private Intelligence

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Local AI design

What happens when two people submit different versions of the same invoice? The total can match down to the cent while the line items change. I use this case to decide where a local AI workflow needs a human reviewer.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Private-Intelligence-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Private-Intelligence-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/local-ai.md)

## A revision that looks like a duplicate

Use the same vendor and invoice ID twice. Change the lines from 3 + 7 cents to 4 + 6. Both add up to 10. This exercise calls the second arrival a duplicate because it retains the total and status under that identity.

![Two invoices have different line items and the same ten-cent total. The second is labeled Duplicate.](docs/decision.svg)

**One limit worth testing.** The SQLite demo processes synthetic arrivals sequentially. It checks arithmetic and reserves a draft. It cannot detect every revision, simulate concurrent writers or authorize a payment. No client records or model services are involved.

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

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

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

Reproduce the figure in a custom file with the following two sequential arrivals. The final flag records a confirmed write.

```json
{"requests":[["Oak","A",[3,7],10,true],["Oak","A",[4,6],10,true]]}
```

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
