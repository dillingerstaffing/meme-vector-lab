# Meme Vector Lab

Experiment: model meme spread like pathogen spread in a population of people (one account = one person who can be infected), and use psyLex dictionary counting as a phenotypic assay of a variant.

- index.html: SIR grid simulation with mutation and superspreaders, epidemic curve, variant share (genomic surveillance), offspring distribution with dispersion k, Rt, generation interval, psyLex specimen scores, paste your own text scorer.
- data.json: psyLex output on 40 recent Elon Musk X posts (2026-12-25 to 2026-12-30), produced by running seanrife/psyLex unmodified inside a sandbox with no network and no home directory.
- meme_dict.dic: hand built 139 entry dictionary, ten categories. Not LIWC.
- run_psylex.py: trusted runner that bridges upstream psyLex import gaps and supplies a light stemmer shim for nltk.

Limits are stated on the page. Word counting describes the variant; it does not measure spread.
