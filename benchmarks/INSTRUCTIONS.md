# How to test a package

These are the instructions for whoever writes the models, usually an AI assistant.

## Layout

```
benchmarks/<package>/<version>/
    RUN.md                              how to install and run this version
    SUMMARY.md                          totals and misses, written by run.py
    causes.csv                          why values miss, written by the author of the models
    US/9128/US9128273B2/example-1.py    the model of one lens
    US/9128/US9128273B2/example-1.csv   its results, written by run.py
```

The path of a model is the path of its lens below `designs/`. Every version of a package has its
own complete set of files, so old results stay valid and can be repeated.

## Which lenses

Not all of the more than 13,000 lenses need a model. The core set is the lenses that have a model in
`benchmarks/optiland/0.7.1/`: 197 lenses, picked to cover every use, surface type and era in the
collection. Do the same set for a new package or version, so that the results can be compared. To
list it:

```
cd benchmarks/optiland/0.7.1 && find . -name '*.py' | sort
```

## Writing a model

1. Read the `lens.md`, all of it. Use only what it says. If something is missing, fix the `lens.md`
   from the source first.
2. Write one Python file by hand that builds the lens the way a careful user of the package would.
   Do not generate models with a converter: a mistake in it would be in every lens.
3. Use the functions of the package for as much as possible, because they are what is tested. If
   the package cannot calculate a quantity, do it in the file from the rays of the package, and say
   so in a comment.
4. The last line of output is one JSON object with a value for every `id` of the expected results.
5. If the package cannot represent the lens, the file prints `UNSUPPORTED: ` and the reason, and
   nothing else.
6. Each file stands alone. It does not import from other models.

## No tuning

- Never change a model, a field or a tolerance to make a value match.
- Never leave out a value because it misses.
- Better sampling is allowed, for all values of that kind.

## Running

```
python benchmarks/run.py <package> <version> [part of a lens path]
```

It compares the results, writes the CSV files and `SUMMARY.md`, and refuses to run with another
version than the one in the path. The status of a value is

- `pass`: within the tolerance
- `fail`: outside of it, or the package returned no number
- `unsupported`: the package cannot represent the lens
- `error`: the model stopped or left out the value

## When a value misses

Check it twice before blaming anyone. First compare every number in the model with the `lens.md` and
the source. Then calculate the value in a second way: with another package or with an independent
program. Write one line per value into `causes.csv` (lens, id, cause, reason) with one of these causes:

- **source**: a mistake in it, too few digits, or something it does not say
- **package**: the package is wrong
- **unknown**: not found

A model error is fixed and does not appear there. Then run `run.py` again, which copies the causes
into `SUMMARY.md`, and `python tools/update_readme.py` for the numbers in the README.

## A new version of a package

Copy the folder of the last version and rename it. Run it, then change only what the new version
needs. Update `RUN.md` and `causes.csv`. The old folder stays as it is.

## A new package

Make the folder, write `RUN.md`, and write the models one by one from the `lens.md` files, not by
translating those of another package. A package that is not used from Python works too: the model
file can start it and print the JSON.
