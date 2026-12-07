---
name: testbor-topic-coverage
description: Murod's ongoing check of which grade 1-4 math topics are already added to TestBor; he sends topic lists and Claude reports what is missing
sources: [chat]
aliases: [список тем, темы 1-4 классы, topic coverage]
---

- [stated] sent a list of already-added topics for grades 0-4 (format "класс→раздел→тема") and will keep sending topic lists; wants Claude to say which topics he has not added yet
- [stated] asked to remember: code phrase "отсортируй лист" — when he says it (with his table's topic list and a DB dump pasted from the admin panel), compare by topic name and give ONLY topic names that are not in his table and have no APPROVED task in the DB; tasks with empty status ("—"), DRAFT or PENDING_APPROVAL count as not approved; answer is names only, one per line; mention if the dump is only one page (e.g. "1 - 100 / 5347")
