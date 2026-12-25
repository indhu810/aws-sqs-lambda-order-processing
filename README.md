# AWS SQS + Lambda — Order Processing

![AWS](https://img.shields.io/badge/AWS-SQS%20%2B%20Lambda-FF9900) ![Python](https://img.shields.io/badge/Python-3.13-3776AB) ![Region](https://img.shields.io/badge/Region-ap--south--1-blue) ![Status](https://img.shields.io/badge/Status-Completed%20%26%20Cleaned%20Up-brightgreen)

Hands-on serverless order-processing project by **Indhu K** — Aspiring Java Developer, learning AWS step by step.

A customer order message waits safely in **Amazon SQS**, automatically triggers **AWS Lambda**, and the processed result is verified in **CloudWatch Logs**. Resources were deleted after practice for cost safety.

## Architecture

```text
Customer Order -> Amazon SQS (indhu-order-queue, Standard)
               -> SQS Trigger (auto-start)
               -> AWS Lambda (indhu-process-order, Python 3.13)
               -> CloudWatch Logs (proof)
```

## Why SQS + Lambda?

Think of a hotel order: the order waits in a queue, the kitchen (Lambda) starts when free, processes it, and the message is removed. If many orders arrive, SQS holds them safely and Lambda works through them — no server to maintain.

## Project Details

| Item | Value |
|---|---|
| Region | Asia Pacific (Mumbai) `ap-south-1` |
| SQS Queue | `indhu-order-queue` (Standard) |
| Lambda Function | `indhu-process-order` (Python 3.13) |
| Test Message | `java book` |
| Proof Log | `Order received by Indhu Lambda: java book` |
| Cleanup | Lambda deleted (0), Queues deleted (0) |
| Visual Guide | [indhu-k-aws-sqs-lambda-infographic.pdf](indhu-k-aws-sqs-lambda-infographic.pdf) |

## Lambda Code

```python
import json

def lambda_handler(event, context):
    for record in event['Records']:
        message = record['body']
        print("Order received by Indhu Lambda:", message)
    return {'statusCode': 200, 'body': json.dumps('Order processed')}
```

- `event` = packet coming from SQS
- `Records` = list of messages in the packet
- `record['body']` = actual message text
- `print(...)` = writes proof to CloudWatch Logs

## Step-by-Step Creation (Steps 1-14)

### Step 1: Open AWS

Open signed-in laptop -> AWS Console -> check region Asia Pacific (Mumbai) ap-south-1.

**Why:** Resources create in Mumbai region.

### Step 2: Create SQS queue

Search SQS -> Simple Queue Service -> Create queue.

**Why:** SQS is the waiting line for messages/orders.

### Step 3: Queue type + name

Select Standard -> Name `indhu-order-queue` -> keep defaults -> Create queue.

**Why:** Standard is easy/fast for practice; FIFO is strict order.

### Step 4: Create Lambda

Search Lambda -> Create Event Function -> Author from scratch.

**Why:** Lambda is worker code; no server to maintain.

### Step 5: Function name + runtime

Name `indhu-process-order` -> Runtime Python 3.13 -> Create function.

**Why:** Python editor works directly; Java needs .jar upload.

### Step 6: Write code

Delete sample code, paste `lambda_function.py` code below.

**Why:** event=SQS packet, Records=messages, body=message text, print=log proof.

### Step 7: Deploy

Click Deploy.

**Why:** Make code live; editing only is not enough.

### Step 8: Connect SQS to Lambda

Function overview -> + Add trigger -> Source SQS -> Queue `indhu-order-queue` -> Add.

**Why:** New SQS message automatically starts Lambda.

### Step 9: Check permission

Configuration -> Permissions -> check execution role.

**Why:** Lambda must read/delete SQS message after success.

### Step 10: Send test message

SQS -> `indhu-order-queue` -> Send and receive messages -> type `java book` -> Send message.

**Why:** Customer order test.

### Step 11: Wait

Wait 10 seconds.

**Why:** SQS gives message to Lambda automatically.

### Step 12: Check proof

Lambda -> Monitor -> View CloudWatch logs -> newest stream: `Order received by Indhu Lambda: java book`.

**Why:** Log proof means full flow worked.

### Step 13: Understand flow

Order -> SQS -> trigger -> Lambda -> CloudWatch log.

**Why:** Real use: orders, email, image work, payment background jobs.

### Step 14: Cleanup

Delete Lambda, then delete SQS queue. Verified Lambda (0), Queues (0).

**Why:** No unused resources, no surprise cost.

## Screenshots (all 36, in order)

### 1. Course video: Creating an AWS Lambda Function (Module 3)

![Screenshot 1](screenshots/01.jpg)

### 2. Create queue: Standard type, name indhu-order-queue

![Screenshot 2](screenshots/02.jpg)

### 3. Queue configuration kept default

![Screenshot 3](screenshots/03.jpg)

### 4. Dead-letter queue / tags default, Create queue

![Screenshot 4](screenshots/04.jpg)

### 5. Queue indhu-order-queue created successfully

![Screenshot 5](screenshots/05.jpg)

### 6. Lambda console: Event Functions, Create Event Function

![Screenshot 6](screenshots/06.jpg)

### 7. Create function: Author from scratch

![Screenshot 7](screenshots/07.jpg)

### 8. Runtime and settings reviewed

![Screenshot 8](screenshots/08.jpg)

### 9. Function name indhu-process-order, Python selected

![Screenshot 9](screenshots/09.jpg)

### 10. Additional settings kept default

![Screenshot 10](screenshots/10.jpg)

### 11. Function created: getting-started panel dismissed

![Screenshot 11](screenshots/11.jpg)

### 12. Function overview before trigger

![Screenshot 12](screenshots/12.jpg)

### 13. Code editor: sample code opened

![Screenshot 13](screenshots/13.jpg)

### 14. Code replaced with SQS order-processing code

![Screenshot 14](screenshots/14.jpg)

### 15. Code deployed successfully

![Screenshot 15](screenshots/15.jpg)

### 16. Function overview: + Add trigger location

![Screenshot 16](screenshots/16.jpg)

### 17. Add trigger: select a source

![Screenshot 17](screenshots/17.jpg)

### 18. Trigger configuration: SQS queue selected

![Screenshot 18](screenshots/18.jpg)

### 19. Trigger added: SQS connected to Lambda diagram

![Screenshot 19](screenshots/19.jpg)

### 20. Configuration > Permissions: execution role checked

![Screenshot 20](screenshots/20.jpg)

### 21. Search SQS in AWS Console

![Screenshot 21](screenshots/21.jpg)

### 22. Queues list: indhu-order-queue

![Screenshot 22](screenshots/22.jpg)

### 23. Send and receive messages page

![Screenshot 23](screenshots/23.jpg)

### 24. Message body typed: java book

![Screenshot 24](screenshots/24.jpg)

### 25. Message sent successfully

![Screenshot 25](screenshots/25.jpg)

### 26. Search Lambda to check processing

![Screenshot 26](screenshots/26.jpg)

### 27. Event Functions list: indhu-process-order

![Screenshot 27](screenshots/27.jpg)

### 28. Function selected in list

![Screenshot 28](screenshots/28.jpg)

### 29. Function overview with SQS trigger, Monitor tab

![Screenshot 29](screenshots/29.jpg)

### 30. Monitor: View CloudWatch logs

![Screenshot 30](screenshots/30.jpg)

### 31. CloudWatch log streams for the function

![Screenshot 31](screenshots/31.jpg)

### 32. PROOF: Order received by Indhu Lambda: java book

![Screenshot 32](screenshots/32.jpg)

### 33. Delete Lambda: Actions > Delete

![Screenshot 33](screenshots/33.jpg)

### 34. Lambda deleted: Event Functions (0)

![Screenshot 34](screenshots/34.jpg)

### 35. SQS queue ready to delete, messages 0

![Screenshot 35](screenshots/35.jpg)

### 36. Queue deleted: Queues (0), cleanup complete

![Screenshot 36](screenshots/36.jpg)

## Interview Points

- **SQS:** managed message queue; messages wait safely until processed.
- **Lambda:** serverless compute; runs only when triggered.
- **Standard vs FIFO:** Standard = high throughput, best-effort order; FIFO = strict order.
- **Why a queue?** Decoupling and buffering — orders are not lost if the worker is busy.
- **Trigger:** event source mapping polls SQS and invokes Lambda automatically.
- **Failure handling:** message reappears after visibility timeout for retry; a DLQ can catch poison messages.
- **Proof/debugging:** CloudWatch Logs.
- **Cost safety:** tiny practice usage is normally within free tier/credits; delete resources after practice.

## Real-Time Use Cases

E-commerce order processing, background email/SMS, image/video processing, payment background jobs, form submissions at scale, decoupling microservices.

## Connect With Me

- LinkedIn: https://www.linkedin.com/in/indhu-k-278530346
- GitHub: https://github.com/indhu810
- Portfolio: https://indhu810.github.io/

## Thank You

Special thanks to **Ulhas Narwade** sir for guiding my cloud learning journey and recommending AWS Builder Center. Connect with him on LinkedIn: https://www.linkedin.com/in/cloud-messenger

---
*Built hands-on by Indhu K while learning AWS Cloud Practitioner Essentials (Module 3: Exploring Compute Services).*
