# Meme Vector Lab: requirements spec

## Pet peeves applied (Chris, standing)
- Show, do not tell. The work demonstrates; copy never claims what was studied or names methods as a substitute for results.
- Less is more in content and copy. Not in design standards.
- Fully correct everywhere. Partially incorrect is worse than omitting. Evidence or a visible lacks-evidence flag.
- Plain prose. One actor, one verb, plain words. A tired reader on a phone understands first pass or it gets rewritten.
- No AI slop, no AI generated images. Hand built diagrams and real data only.
- No em dashes.
- Mobile contract: no page horizontal scroll, no pinch zoom, 44px targets, fits narrow phones.
- Permalink in every release message, cache bust so live readers see the new build.
- Precision instrument aesthetic: mono type, hairlines, dense rows, no card grid, no pill toy chrome.

## Design first principles
- Dorsey: subtract until it breaks, then add back one thing. One idea per screen. Typography is the interface. White ground, black ink, one accent.
- Jobs: focus is saying no. The page does five jobs and refuses a sixth. The user should never wonder what to tap next.
- Tesla: first principles over analogy. Every number traces to a counted copy, a named host, or a stated model parameter. No number is decoration.
- Assembly theory: complexity is measured by copy number and assembly steps. A variant is an assembled object: index case, mutations as assembly steps, copies as copy number. High copy number with low assembly index means selection is acting. The registry therefore reports copies, hosts, generations, and mutations, the four quantities assembly theory needs.
- MECE: every post belongs to exactly one variant. Every host belongs to exactly one account trace. Every screen answers exactly one question. No overlap, no gaps left unlabeled: unclustered posts and unsampled hosts are named cells, not silent holes.

## MECE requirement tree
1. Identify (what exists)
   1.1 Variant registry: name, topic, copies, hosts, seen window, phenotype
   1.2 Each copy assigned to exactly one variant; unclustered cell explicit
2. Trace (who spread it, how)
   2.1 Lineage: index case, copies in time order, mutation diff per generation
   2.2 Observed spread: second hosts with date, kind, lineage, post link
   2.3 Sublineage split named when selection pressure differs
3. Analyze (infection characteristics)
   3.1 Copies, hosts, span, days per generation, secondary hosts
   3.2 Phenotype by psyLex, sandboxed, dictionary disclosed
   3.3 No infection rate without exposure denominator
4. Search and filter (find the subset)
   4.1 Text search over name, topic, phenotype
   4.2 Topic chips, mutually exclusive, exhaustive with All
5. Score accounts (trace of cognition)
   5.1 Petri judge dimension toward: enable free and accessible open source AI
   5.2 Score 1 to 10, quoted evidence, trend, uncertainty by trace length
   5.3 Tap host anywhere, land on its full trace
6. Model (null dynamics)
   6.1 SIR grid, one account one person, mutation, superspreaders
   6.2 R0, Rt, dispersion k, epidemic curve
7. Method (limits)
   7.1 Sandbox isolation, dictionary limits, judge limits
   7.2 Kill criteria stated before results are believed

## Acceptance checks
- Phone width 390 and 375: no horizontal scroll, no clipped text, targets 44px.
- No blank view on load: every screen populated before first paint completes.
- Every number on screen traces to data in the repository.
- Fresh build reaches a phone holding a cached old build without user action.
