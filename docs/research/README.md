# Building a test set for the research assistant

This folder holds the template for the **questions and documents we will test the assistant with**.
We need your help because you know what a real question looks like and what a correct answer has to
contain. Questions written by the development team only measure whether the assistant matches our own
patterns; yours measure whether it helps with real work.

## What the assistant does (in short)

You ask a question about a set of regulatory documents. It finds the passages that bear on the
question and shows you **quotes taken word for word from the documents**, each with its document,
version and page. If the documents do not answer the question, it says so instead of guessing. It does
not summarise or rephrase, and a person still reviews every answer before it is used.

## What we are asking you for

1. **A document set**: the guidelines and regulatory documents you would actually consult for a real
   project. Please send titles, versions and where we can get each file.
2. **20 to 30 real questions**, written the way you would ask them, in the file
   [expert-question-template.csv](expert-question-template.csv). A first batch of about ten is enough to
   start; we can add more later.

### Which documents can you include?

For now please use **publicly available documents only** (for example published FDA and ICH
guidance). When the assistant's language model is switched on, the question and the passages it finds
are sent to an outside service, so nothing confidential should go into this test set.

## How to fill in the template

Open the CSV in a spreadsheet. Delete the three `EXAMPLE` rows and add one row per question.

| Column | What to put |
|---|---|
| `id` | Any short label, for example `Q01` |
| `question_as_you_would_ask_it` | Your own wording, as you would type it |
| `what_you_are_doing_when_you_ask` | The task behind it, for example "preparing a response to a deficiency letter" |
| `document_that_answers_it` | The document title and version |
| `page_or_section` | The page, section or table number where the answer is |
| `answer_must_include` | What a correct answer has to contain: the value, its unit, any condition or exception |
| `answerable_from_the_documents` | `yes`, `partly` or `no` |
| `cost_of_a_wrong_answer` | `low`, `medium` or `high` |
| `how_often_you_need_this` | for example `daily`, `weekly`, `monthly`, `rarely` |
| `how_you_find_it_today` | Search the PDF, ask a colleague, a spreadsheet, and so on |
| `notes` | Anything else we should know |

### What makes a good set

- **Real questions**, including the ones that take you the longest today.
- **A mix of kinds**: a single value from a table, a definition, a "why" question, and a comparison
  across documents.
- **A few the documents do not answer** (mark them `no`). We need to check that the assistant stays
  silent when it should.
- **A few where only part of the question is covered** (mark them `partly`), and tell us what you would
  want to see in that case.
- Mark the **cost of a wrong answer** honestly. It tells us which mistakes matter most.

## What happens next

1. We load your documents and run your questions through the assistant.
2. We score each answer against what you said a correct answer must contain, and report:
   how often it found the right passage, how often it answered correctly, and how often it correctly
   stayed silent.
3. We bring you the results, **including the answers it got wrong**, and ask you to tell us which of
   those mistakes matter and what the assistant should do instead.

## What the results do and do not mean

- A "correct" answer means the quotes contain what you said they should and come from the right
  page. It is **not** a scientific sign-off.
- The assistant's "verified" label only means the quoted text really appears in the document. It does
  not mean the answer is right for your situation.
- With a small set the percentages are rough. We report a range with each figure for that reason.

## Questions

Contact the development team.
