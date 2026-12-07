---
name: testbor-inspector
description: Updating the TestBor Inspector browser extension (Firefox/Chrome) after the TestBor site redesign; testbor-217.vercel.app, admin.testbor.com
sources: [chat]
aliases: [TestBor Inspector, rentgen TestBor, inspection dump, Спектр]
---

- [stated] TestBor site was redesigned: MathType and TinyMCE removed in favour of the site's own editors; JSON copy/paste and HTML view added in many places
- [stated] wants to update the Inspector extension (Firefox-fixed build) for the new site, reusing the existing one rather than rewriting from scratch unless needed; refers to it as «Спектр» collection
- [stated] has a project instruction file for the TestBor folder (translation/review of math tasks)
- [stated] wants the Inspector popup lean: a single copy-task button giving the task as code (HTML blocks and JSON for UZ/RU and parameters) to paste into AI for translation/checking; does not need Download JSON, Export for AI Review, Python Review or AI Review; keeps the recorder (Start/Stop/Export/Clear) for occasional use
- [stated] has no access to the TestBor site's code, only the extension; wants one-click automation in the extension (e.g. auto-filling the IF_ELSE template when a new parameter of type IF_ELSE is added) instead of manually pasting from the clipboard
- [stated] uses IF_ELSE parameters only for non-negative integers (no negatives, no decimals); was given the IF_ELSE template when they started the job
- [stated] works as a reviewer (проверяющий) of TestBor tasks; AI-based checking keeps hallucinating nitpicks (e.g. non-existent spaces) and ignores the template, so they re-check by hand one task at a time; wants the extension to make reviewing easier
- [stated] wants the Inspector to copy everything one-to-one from the live editor, with no normalization or trimming (long links and service markup kept), including the contents of the «Озвучить текст» dialog («Текст для озвучивания») for every audio, because a dump once showed one {{c}} while the editor had two; plans to update the extension via Claude Code, then recollect a dump
