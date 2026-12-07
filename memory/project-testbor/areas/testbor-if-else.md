---
name: testbor-if-else
description: How Murod uses IF_ELSE template parameters in TestBor tasks (word-form declension), value ranges and writing convention
sources: [chat]
aliases: [IF_ELSE, IF/ELSE, склонение в шаблонах]
---

- [stated] uses IF_ELSE parameters only with integer, non-negative values (no negatives, no decimals), so no need to cover those cases; usual pattern is the 11–14 exception first, then "ends in 1", then "ends in 2–4", else plural
- [stated] shared TestBor CORRELATED parameter format: a separate param, e.g. `{"name":"m","optionType":"CORRELATED","stringList":["v","r"]}`, whose stringList names the STRING_LIST params that share the same index (the lists themselves are normal STRING_LIST params)
- [stated] in the parameters JSON the CORRELATED param(s) must stand above the STRING_LIST params they link (not necessarily the very first item of the list; fine after `o` if the linked lists are below); when a name must stand in another case (e.g. genitive after "у"), keep the name from the original and add a case-form STRING_LIST plus CORRELATED, don't replace the name with a generic word like "девочки"
- [stated] his IF_ELSE param format (from his own params JSON): `{"name":"EE","type":"IF_ELSE","stringList":["((e%100)>10)&((e%100)<15)","долей","Eq(e%10,1)","доли","((e%10)>1)&((e%10)<5)","долей","долей"]}` — alternating condition / result pairs, last item is the else value; used in text as `{{EE}}` right after the number (e.g. "разности <e> {{EE}}")
- [stated] TestBor parameter names must not differ only by letter case (e.g. `a` and `A`, `m` and `M`, `n` and `N`): a param like `A` built from `a`, with a later param referencing `A`, triggers the error "A template condition could not be evaluated. Check its expression and variable definitions."; check dependencies and case-duplicate names when this error appears
- [stated] a CORRELATED param placed below a list it links does not link it; when the linked list (e.g. `M`) is pinned first and the CORRELATED can't be moved above it (it drops back down on save), his fix: create a new STRING_LIST copy (e.g. `n`, same values in the same order), replace `{{M}}` with `{{n}}` in the RU text, and add a new CORRELATED linking `n` with the other list (e.g. `man_n`)
- [stated] when he writes «фелс» / «Ей Фелс» he means IF_ELSE (e.g. for a visible «ананас(а/ов)», which he expects to be handled with IF_ELSE)
