"""Trusted runner. Executes the untrusted psyLex source inside the sandbox.

The sandbox gives this process no network, no home directory, and only the
files declared on the run-sandboxed command line. Nothing here can reach
GitHub, X, or any credential store: those files are simply not in the box.

psyLex upstream has two gaps this runner bridges without editing its code:
1. readDict.py and wordCount.py use collections/re/sys/nltk names they never
   import. We inject those names into each module's globals before exec.
2. nltk is not installed and the sandbox has no network to fetch it, so we
   supply a minimal nltk shim: RegexpTokenizer, FreqDist, PorterStemmer.
   The stemmer is a light suffix stripper, disclosed in the output. The
   dictionary is mostly exact words, so stemming touches few entries.
"""
import collections
import json
import re
import sys
import types


class RegexpTokenizer:
    def __init__(self, pattern):
        self.pattern = re.compile(pattern)

    def tokenize(self, text):
        return self.pattern.findall(text)


class FreqDist(collections.Counter):
    pass


class PorterStemmer:
    SUFFIXES = [
        "ational", "iveness", "fulness", "ousness", "ization", "tional",
        "biliti", "lessli", "entli", "ation", "alism", "aliti", "ousli",
        "iviti", "fulli", "enci", "anci", "abli", "izer", "ator", "alli",
        "bli", "eli", "ing", "edly", "edly", "ed", "ly", "es", "s",
    ]

    def stem(self, word):
        w = word.lower()
        if len(w) <= 3:
            return w
        for suf in self.SUFFIXES:
            if w.endswith(suf) and len(w) - len(suf) >= 3:
                w = w[: -len(suf)]
                break
        if w.endswith("e") and len(w) > 4:
            w = w[:-1]
        return w


nltk_shim = types.ModuleType("nltk")
nltk_shim.RegexpTokenizer = RegexpTokenizer
nltk_shim.FreqDist = FreqDist
nltk_shim.PorterStemmer = PorterStemmer
sys.modules["nltk"] = nltk_shim


def load_psylex_module(path):
    with open(path) as f:
        source = f.read()
    module = types.ModuleType(path)
    module.__dict__.update(
        {
            "collections": collections,
            "re": re,
            "sys": sys,
            "nltk": nltk_shim,
            "RegexpTokenizer": RegexpTokenizer,
        }
    )
    exec(compile(source, path, "exec"), module.__dict__)
    return module


def main():
    psylex_dir, dict_path, corpus_path, out_path = sys.argv[1:5]
    read_dict_mod = load_psylex_module(psylex_dir + "/psyLex/readDict.py")
    word_count_mod = load_psylex_module(psylex_dir + "/psyLex/wordCount.py")

    dict_output, cat_list = read_dict_mod.readDict(dict_path)
    cat_list = list(cat_list)

    with open(corpus_path) as f:
        posts = json.load(f)

    per_post = []
    total_counts = collections.Counter()
    total_words = 0
    total_classified = 0
    for post in posts:
        out_list, tokens, wc, classified, perc = word_count_mod.wordCount(
            post["text"], dict_output, cat_list
        )
        counts = dict(out_list)
        per_post.append(
            {
                "date": post.get("date", ""),
                "url": post.get("url", ""),
                "text": post["text"],
                "words": wc,
                "classified": classified,
                "counts": counts,
            }
        )
        total_counts.update(counts)
        total_words += wc
        total_classified += classified

    result = {
        "tool": "psyLex (seanrife/psyLex), run unmodified in sandbox",
        "dictionary": "meme_dict.dic, hand built for this experiment, not LIWC",
        "stemmer": "light suffix stripper shim, nltk unavailable offline",
        "posts": len(posts),
        "total_words": total_words,
        "classified_words": total_classified,
        "classified_pct": round(100.0 * total_classified / total_words, 2)
        if total_words
        else 0,
        "category_counts": dict(total_counts),
        "category_pct_of_words": {
            k: round(100.0 * v / total_words, 2) if total_words else 0
            for k, v in total_counts.items()
        },
        "per_post": per_post,
    }
    with open(out_path, "w") as f:
        json.dump(result, f, indent=2)
    print(json.dumps({k: result[k] for k in result if k != "per_post"}, indent=2))


if __name__ == "__main__":
    main()
