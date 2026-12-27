# LensAtlas

Lens designs from patents and open literature, written down in one uniform format, with the numbers
that each source prints about its lens. Optics packages are run on them to see whether they get the
same numbers.

The two goals:

1. **A reference of lens designs.** Each lens has one readable file with its description,
   prescription and expected results, next to the text and drawings of its source.
2. **A test of open source optics packages.** Real lenses with published results show where a
   package is right and where it is not. Results are kept for every package and version.

## Lenses

<!-- lenses -->

There are **13,685 lenses** from 3,068 sources.

| use | lenses | no aspheres | aspheric | elements | focal length (mm) |
|---|---:|---:|---:|---|---|
| **Phone and other miniature cameras** | 5,246 | 0 | 5,246 | 2 to 11 | 0.39 to 10 |
| &emsp;1 to 3 elements | 266 | 0 | 266 | 2 to 3 | 0.39 to 8.2 |
| &emsp;4 elements | 650 | 0 | 650 | 4 | 0.6 to 9.9 |
| &emsp;5 elements | 1,500 | 0 | 1,500 | 5 | 0.6 to 10 |
| &emsp;6 elements | 1,513 | 0 | 1,513 | 6 | 0.55 to 9.9 |
| &emsp;7 elements | 849 | 0 | 849 | 7 | 0.65 to 9.6 |
| &emsp;8 elements or more | 468 | 0 | 468 | 8 to 11 | 0.92 to 10 |
| **Zoom lenses for cameras** | 4,162 | 659 | 3,503 | 4 to 37 | 0.47 to 2,945 |
| &emsp;up to 3x | 1,486 | 329 | 1,157 | 4 to 32 | 0.47 to 775 |
| &emsp;3x to 6x | 1,225 | 198 | 1,027 | 5 to 30 | 0.99 to 776 |
| &emsp;6x to 12x | 641 | 8 | 633 | 5 to 34 | 1 to 968 |
| &emsp;over 12x | 810 | 124 | 686 | 7 to 37 | 1 to 2,945 |
| **Camera lenses, normal field** | 2,371 | 875 | 1,496 | 2 to 45 | 0.19 to 588 |
| &emsp;F-number not given | 480 | 278 | 202 | 2 to 29 | 0.43 to 200 |
| &emsp;f/2 or faster | 859 | 257 | 602 | 2 to 32 | 0.9 to 150 |
| &emsp;f/2 to f/4 | 861 | 227 | 634 | 2 to 37 | 0.19 to 588 |
| &emsp;slower than f/4 | 171 | 113 | 58 | 2 to 45 | 0.32 to 588 |
| **Wide-angle and fisheye** | 1,410 | 97 | 1,313 | 2 to 30 | 0.19 to 103 |
| &emsp;full field 90 to 120 degrees | 954 | 37 | 917 | 2 to 30 | 0.19 to 76 |
| &emsp;full field over 120 degrees | 456 | 60 | 396 | 2 to 23 | 0.23 to 103 |
| **Telephoto and other narrow fields** | 417 | 210 | 207 | 2 to 30 | 0.98 to 1,180 |
| &emsp;f/2 or faster | 33 | 28 | 5 | 5 to 17 | 1 to 152 |
| &emsp;f/2 to f/4 | 261 | 96 | 165 | 2 to 30 | 1 to 588 |
| &emsp;slower than f/4 | 123 | 86 | 37 | 5 to 27 | 0.98 to 1,180 |
| **Infrared** | 12 | 0 | 12 | 3 to 7 | 1.5 to 190 |
| **Microscopes and stereo microscopes** | 21 | 16 | 5 | 3 to 18 | 0.37 to 300 |
| **Endoscopes** | 5 | 4 | 1 | 3 to 9 | 0.96 to 1.5 |
| **Telescopes** | 7 | 1 | 6 | 2 to 3 | 10 to 149,583 |
| **Freeform off-axis cameras** | 4 | 0 | 4 | 3 | 90 to 95 |
| **Projection, with anamorphic** | 5 | 4 | 1 | 4 to 12 | 20 to 100 |
| **Lithography** | 5 | 1 | 4 | 6 to 33 | 5,198 |
| **Spectrometers** | 13 | 13 | 0 | 1 to 7 | 160 |
| **Eyepieces** | 2 | 2 | 0 | 7 to 8 | 10 |
| **Laser scanning** | 2 | 2 | 0 | 5 | 300 to 330 |
| **Other** | 3 | 3 | 0 | 1 to 2 | 20 |

| what they have | lenses |
|---|---:|
| even aspheres | 10,710 |
| odd aspheres | 1,050 |
| conics | 139 |
| freeform polynomials | 5 |
| cylinders and toroids | 5 |
| diffractive surfaces or gratings | 10 |
| gradient index | 2 |
| mirrors | 25 |
| tilted or decentered parts | 16 |
| several zoom or focus positions | 4,189 |
| object at a finite distance | 271 |
| infrared, beyond 2 um | 14 |
| extreme ultraviolet | 3 |

How they were read: 13,580 by a program from patent tables, 77 from the LensLibrary, 28 by an AI from the source.

<!-- end of lenses -->

[catalog/designs.csv](catalog/designs.csv) lists every lens with its main data. Start there to find one
by type, focal length, F-number, field or owner. Most lenses were read by a program and checked by
calculation, not by a person. The header of each file says so.

Ten lenses to look at first, each of a different kind:
[wide-angle eyepiece](designs/US/4286/US4286844A/table-1/lens.md),
[phone lens](designs/US/9678/US9678314B2/embodiment-1/lens.md),
[camera zoom](designs/US/9128/US9128273B2/example-1/lens.md),
[catadioptric telescope](designs/US/4342/US4342503A/table-1/lens.md),
[diffractive infrared lens](designs/US/5880/US5880879A/table-1/lens.md),
[gradient-index lenses](designs/US/5235/US5235464A/comparison-2/lens.md),
[freeform mirrors for EUV lithography](designs/US/8810/US8810903B2/example-1/lens.md),
[infrared lens with Strehl ratios](designs/US/5251/US5251063A/table-1/lens.md),
[anamorphic cinema lens](designs/US/6310/US6310731B1/table-1/lens.md),
[phone lens with a curved image](designs/papers/2023/10.3390_mi15010064/table-1/lens.md).

## Results

A part of the lenses has a model in each package. The model calculates the numbers that the source
prints, and they are compared.

<!-- results -->

| package | lenses | values | match | miss | not supported | misses caused by the package |
|---|---:|---:|---:|---:|---:|---:|
| [Optiland 0.7.1](benchmarks/optiland/0.7.1/SUMMARY.md) | 10 | 117 | 98 | 19 | 0 | 4 |
| [RayOptics 0.9.12](benchmarks/rayoptics/0.9.12/SUMMARY.md) | 10 | 117 | 82 | 12 | 23 | 0 |

Matching values by kind of lens:

| lenses with | [Optiland 0.7.1](benchmarks/optiland/0.7.1/SUMMARY.md) | [RayOptics 0.9.12](benchmarks/rayoptics/0.9.12/SUMMARY.md) |
|---|---|---|
| spheres only | 2 of 4 | 2 of 4 |
| aspheres | 73 of 85 | 75 of 85 |
| several zoom or focus positions | 17 of 17 | 17 of 17 |
| a field of 90 degrees or more | 2 of 4 | 2 of 4 |
| cylinders or toroids | 5 of 5 | 5 of 5 |
| diffractive surfaces or gratings | 8 of 9 | 8 of 9 |
| gradient index | 5 of 7 | not supported |
| mirrors | 16 of 21 | 3 of 5 |
| tilted or decentered parts | 13 of 16 | not supported |
| freeform surfaces | 13 of 16 | not supported |

<!-- end of results -->

A miss does not mean that the package is wrong. Most come from too few digits, missing information
or mistakes in the source. The page of each package names every miss and its cause.

## How it is organized

- `designs/`: the lenses. [FORMAT.md](FORMAT.md) describes the files.
- `catalog/`: the list of lenses, the list of all patents and papers that were examined, with the
  reason if one can't be used, and the lenses that several sources share.
- [ADDING.md](ADDING.md): how to add a lens, by hand or many by program.
- `benchmarks/`: a model of each lens for each package version, with its results.
  [INSTRUCTIONS.md](benchmarks/INSTRUCTIONS.md) says how to add a package or a version.
- `tools/`: checks, the search for duplicates, and the programs that find and read patents.

```
python tools/check_format.py            # format of all files, writes catalog/designs.csv
python tools/examined.py US9128273      # was this patent looked at before?
python benchmarks/run.py optiland 0.7.1
python tools/update_readme.py           # the numbers on this page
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
