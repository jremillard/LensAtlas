# How to test a package

These are the instructions for whoever writes the models, usually an AI assistant.

## Layout

```
benchmarks/<package>/<version>/
    RUN.md                              how to install and run this version
    SUMMARY.md                          totals and faults of the package, written by run.py
    bugs.md                             faults of the package that these lenses show, copied into SUMMARY.md
    misses.csv                          every value that misses, with its cause, written by run.py
    causes.csv                          why values miss, written by the author of the models
    issues.csv                          faults reported to the authors of the package, if any
    US/9128/US9128273B2/example-1.py    the model of one lens
    US/9128/US9128273B2/example-1.csv   its results, written by run.py
```

The path of a model is the path of its lens below `designs/`. Every version of a package has its
own complete set of files, so old results stay valid and can be repeated.

`benchmarks/zemax/not-run/` has files but no results, because nobody has run them in Zemax yet. Its
[RUN.md](zemax/not-run/RUN.md) says how. The `lens.md` files and their sources are what counts, never the
files of a package.

## Which lenses

37,875 of the 42,851 lenses have a model for Optiland 0.7.1 and RayOptics 0.9.12.
[missing_models.csv](missing_models.csv) lists the others with the reason: mostly tilted parts, freeform, toroidal,
diffractive and gradient-index surfaces, for which a model has to be written by hand, and lenses whose only printed
values are of another kind, such as the magnification of a viewfinder.

- The **core set** of 246 lenses has models written by hand by an AI: at least one lens of every
  use, surface type and era, and all lenses with special surfaces or tilted parts. Start a new
  package or version with these.
- The other models were written by a throwaway program from the `lens.md` files. They say so at the
  top. The program was tested on the core lenses first: it gave the same results as the models
  written by hand. All of these lenses are of the same simple kind: centered, with spherical, conic
  or aspheric surfaces, or mirrors in line. For anything else write the model by hand. The models added on 2026-12-30 use
  the printed index at the main wavelength and no dispersion, because no compared value needs it.

To list the core set:

```
grep -rL "Written by a program" --include='*.py' benchmarks/optiland/0.7.1
```

## Writing a model

1. Read the `lens.md`, all of it. Use only what it says. If something is missing, fix the `lens.md`
   from the source first.
2. Write one Python file by hand that builds the lens the way a careful user of the package would.
   Never put a converter into the repository or let models share code: each model has to be
   readable and correct on its own.
3. Use the functions of the package for as much as possible, because they are what is tested. If
   the package cannot calculate a quantity, do it in the file from the rays of the package, and say
   so in a comment.
4. The last line of output is one JSON object with a value for every `id` of the expected results.
5. If the package cannot represent the lens, the file prints `UNSUPPORTED: ` and the reason, and
   nothing else.
6. Each file stands alone. It does not import from other models.
7. The printed half field is the angle of the chief ray. If the object is close, check that the package
   starts the chief ray at this angle. Optiland and RayOptics place the object point with the
   paraxial entrance pupil, so their real chief ray has another angle. The models here trace that
   ray with the object at infinity: it is the same ray.
8. Look at the height of the chief ray at the stop. Both packages can end at a ray that misses its
   center, or at a second ray that also goes through it, without a warning.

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
- `not calculated`: the model gives `null`, because the program that wrote it does not know this kind of value.
  The package may well be able to calculate it.

## When a value misses

Check it twice before blaming anyone. First compare every number in the model with the `lens.md` and
the source. Then calculate the value in a second way: with another package or with an independent
program. Write one line per value into `causes.csv` (lens, id, cause, reason) with one of these causes:

- **source**: a mistake in it, too few digits, or something it does not say
- **package**: the package is wrong
- **unknown**: not found, or not clear who is to blame

A model error is fixed and does not appear there. Describe a fault of the
package once in `bugs.md`, with the best example. When it is reported to the authors of the package, add the problem and the address of the issue to `issues.csv`. Then run `run.py` again, which
copies the causes and issues into `SUMMARY.md`, and `python tools/update_readme.py` for the numbers in the README.

## A new version of a package

Copy the folder of the last version and rename it. Run it, then change only what the new version
needs. Update `RUN.md`, `causes.csv` and `issues.csv`. The old folder stays as it is.

## A new package

Make the folder, write `RUN.md`, and write the models one by one from the `lens.md` files, not by
translating those of another package. A package that is not used from Python works too: the model
file can start it and print the JSON.
