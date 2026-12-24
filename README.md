# Directory Days

[Browse the directory](https://coolcode.ca/directorydays/) · [Branch data](web/data/directory.json)

<!-- coolcode:guide -->
Look up angelfire.com. Editors filed 23,347 of its links across 2,132 grouped branches. A shared hosting domain can represent thousands of individual pages. Pin Computers and switch to Video games to compare the share of distinct hosts that also appeared in a later top million.
<!-- /coolcode:guide -->

## Scope and credit

The [DMOZ contributors’ 2015 RDF edition](https://archive.org/details/dmoz-rdf-20150327) is marked [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). DMOZ contributors created the directory. CoolCode grouped its categories, removed page addresses and descriptions, normalized hostnames, and calculated the comparisons. Source extraction uses the March 22 content dump, archived March 27. It counts placement elements inside Topic, including link1. ExternalPage descriptions are separate records, so their count need not match the placements.

For each eligible HTTP(S) listing, keep an ASCII hostname, lowercased, with the first www and trailing dot removed. Reject credentials, missing or malformed hosts, numeric addresses and unsupported schemes. Non-ASCII names use Python’s IDNA encoder. The input has 3,792,457 placement elements under Top, of which 3,789,421 map to 2,686,752 distinct hosts. A parent counts all descendant placements and deduplicates their hostnames across branches. Some categories have direct placements. The original grouping is condensed to three levels, with additional depth for Internet, Software, Video Games and Canada. A locality's initial is folded into its name. Empty paths are omitted from browsing. Representative examples are selected by the smallest CRC32 values for a stable sample.

Comparison uses the [Tranco list N4ZGW](https://tranco-list.eu/list/N4ZGW), generated 23 December 2026. Credit to Victor Le Pochat, Tom Van Goethem, Samaneh Tajalizadehkhoob, Maciej Korczyński and Wouter Joosen, “Tranco: A Research-Oriented Top Sites Ranking Hardened Against Manipulation”, NDSS 2019. Only exact hostname membership is compared. Visitors should avoid interpreting the result as a survival rate. Domain ownership and content change, some addresses refer to shared hosting, and many active domains never make the ranking.

The branch file holds rows indexed by ID. Fields are path, original topics, placements, ranked placements, hosts, ranked hosts, placement counts for com, org, net, ca and all other endings, then up to eight example hosts. The numbered .bin assets are gzip-compressed JSON objects keyed by hostname, with placement count, grouped branch count, ranking match flag and up to 25 branch IDs in archive order. Bucket numbers use a polynomial mod 64. The browser requests one block for each lookup and never connects to the entered host. The explicit external link opens the Wayback Machine.

## Rebuild and extend

Use recent Python 3, curl and Node 22+. Store source data outside this repository. The extractor downloads validated ranges of one WARC record, decompresses the outer and inner streams, and checks the release date and counts. See scripts/read_archive.py for offsets from the archive's CDX index. Reproduction uses the content file only.

```sh
python3 scripts/extract.py /tmp/dmoz-20150322
python3 scripts/catalogue.py /tmp/dmoz-20150322
node --test tests/*.test.mjs
python3 -m unittest discover -s tests -v
python3 scripts/build.py
python3 -m pip install -r tests/browser-requirements.txt
python3 -m playwright install chromium
python3 tests/browser_smoke.py
```

Edit web/data/guide.json for branch presets and example names. For another release keep this edition intact, use a separate cache, recheck WARC offsets, input counts and case handling, then publish a separate version of the index with independent IDs. Test with a known host and missing host before committing source, data and documentation to main. Pages tests and publishes the offline build. Verify the live URL and refresh the CoolCode catalogue and guide. This fixed historical comparison has no scheduled collector.
