# LensAtlas

Lens designs from patents and open literature, written down in one uniform format, with the numbers
that each source prints about its lens. Optics packages are run on them to see whether they get the
same numbers.

The two goals:

1. **A reference of lens designs.** Each lens has one readable file with its description,
   prescription and expected results, next to the text and drawings of its source.
2. **A test of open source optics packages.** Real lenses with published results show where a
   package is right and where it is not. Results are kept for every package and version.

There are more than 13,000 lenses from more than 3,000 US patents.
[catalog/designs.csv](catalog/designs.csv) lists all of them with their main data, so start there to
find a lens by type, focal length, F-number, field or owner.

The first ten were chosen to be as different as possible, and were read by an AI together with the
plots in the source. Most of the others were read by a program and checked by calculation, which
their header says (`reading: program`).

## The first ten lenses

| lens | source | what it tests |
|---|---|---|
| [Wide-angle eyepiece, 90 degree field](designs/US/4286/US4286844A/table-1/lens.md) | US 4,286,844, 1981 | extreme angles, astigmatism |
| [Six-element phone lens](designs/US/9678/US9678314B2/embodiment-1/lens.md) | US 9,678,314, 2017 | strong aspheres |
| [Compact camera zoom, 7.5x](designs/US/9128/US9128273B2/example-1/lens.md) | US 9,128,273, 2015 | five zoom positions |
| [Two-element catadioptric telescope](designs/US/4342/US4342503A/table-1/lens.md) | US 4,342,503, 1982 | mirrors, surfaces used several times |
| [Diffractive infrared objective](designs/US/5880/US5880879A/table-1/lens.md) | US 5,880,879, 1999 | diffractive surface |
| [Two gradient-index lenses](designs/US/5235/US5235464A/comparison-2/lens.md) | US 5,235,464, 1993 | gradient index |
| [Six freeform mirrors for EUV lithography](designs/US/8810/US8810903B2/example-1/lens.md) | US 8,810,903, 2014 | tilted freeform mirrors |
| [Three-element infrared lens](designs/US/5251/US5251063A/table-1/lens.md) | US 5,251,063, 1993 | Strehl ratio and MTF |
| [Anamorphic cinema projection lens](designs/US/6310/US6310731B1/table-1/lens.md) | US 6,310,731, 2001 | cylinders |
| [Phone lens with a curved image](designs/papers/2023/10.3390_mi15010064/table-1/lens.md) | Micromachines 15, 64, 2023 | exact ray angles, curved image |

## Results

| package | match | miss | not supported | misses caused by the package |
|---|---|---|---|---|
| [Optiland 0.7.1](benchmarks/optiland/0.7.1/SUMMARY.md) | 98 | 19 | 0 | [4](benchmarks/optiland/0.7.1/MISMATCHES.md) |
| [RayOptics 0.9.12](benchmarks/rayoptics/0.9.12/SUMMARY.md) | 82 | 12 | 23 | [0](benchmarks/rayoptics/0.9.12/MISMATCHES.md) |

There are 117 values, 94 printed and 23 read from plots. A miss does not mean that the package is
wrong: most come from too few digits, missing information or mistakes in the source. The package
pages give the reason for each.

## How it is organized

- `designs/`: the lenses. [FORMAT.md](FORMAT.md) describes the files.
- `benchmarks/`: a model of each lens for each package version, with its results.
  [INSTRUCTIONS.md](benchmarks/INSTRUCTIONS.md) says how to add a package or a version.
- `tools/`: a format checker, which also writes the catalog, a check of the focal lengths, and the
  program that wrote the lens files of the patents that were read by program.

```
python tools/check_format.py
python tools/check_first_order.py
python benchmarks/run.py optiland 0.7.1
```

The patent texts make the repository large. To get only the lens files, use a sparse checkout:

```
git clone --filter=blob:none --no-checkout https://github.com/jremillard/lensatlas
cd lensatlas
git sparse-checkout set --no-cone '/*' '!text.md' '!figures/'
git checkout
```

The lens files and models are written by an AI assistant from the sources, and not yet reviewed by
an optical designer. Corrections are welcome.

## Credits and license

MIT, see [LICENSE](LICENSE). The project grew out of
[LensLibrary](https://github.com/nzhagen/LensLibrary) by Nathan Hagen. Source texts and drawings are
not covered by the MIT license: see [NOTICE.md](NOTICE.md).
