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

There are **13,611 lenses** from 3,044 sources.

| use | lenses | no aspheres | aspheric | elements | focal length (mm) |
|---|---:|---:|---:|---|---|
| **Phone and other miniature cameras** | 5,242 | 0 | 5,242 | 2 to 11 | 0.39 to 10 |
| &emsp;1 to 3 elements | 264 | 0 | 264 | 2 to 3 | 0.39 to 8.2 |
| &emsp;4 elements | 650 | 0 | 650 | 4 | 0.6 to 9.9 |
| &emsp;5 elements | 1,498 | 0 | 1,498 | 5 | 0.6 to 10 |
| &emsp;6 elements | 1,508 | 0 | 1,508 | 6 | 0.55 to 9.9 |
| &emsp;7 elements | 849 | 0 | 849 | 7 | 0.65 to 9.6 |
| &emsp;8 elements or more | 473 | 0 | 473 | 8 to 11 | 0.92 to 10 |
| **Zoom lenses for cameras** | 4,146 | 588 | 3,558 | 4 to 37 | 0.47 to 2,945 |
| &emsp;up to 3x | 1,485 | 295 | 1,190 | 4 to 32 | 0.47 to 775 |
| &emsp;3x to 6x | 1,220 | 178 | 1,042 | 5 to 30 | 0.99 to 776 |
| &emsp;6x to 12x | 635 | 2 | 633 | 5 to 34 | 1 to 968 |
| &emsp;over 12x | 806 | 113 | 693 | 7 to 37 | 1 to 2,945 |
| **Camera lenses, normal field** | 2,329 | 719 | 1,610 | 2 to 45 | 0.19 to 588 |
| &emsp;F-number not given | 428 | 142 | 286 | 2 to 17 | 0.43 to 200 |
| &emsp;f/2 or faster | 856 | 255 | 601 | 2 to 32 | 0.9 to 150 |
| &emsp;f/2 to f/4 | 873 | 213 | 660 | 2 to 37 | 0.19 to 588 |
| &emsp;slower than f/4 | 172 | 109 | 63 | 2 to 45 | 0.32 to 588 |
| **Wide-angle and fisheye** | 1,412 | 93 | 1,319 | 2 to 30 | 0.19 to 103 |
| &emsp;full field 90 to 120 degrees | 954 | 36 | 918 | 2 to 30 | 0.19 to 76 |
| &emsp;full field over 120 degrees | 458 | 57 | 401 | 2 to 23 | 0.23 to 103 |
| **Telephoto and other narrow fields** | 404 | 204 | 200 | 2 to 30 | 1 to 1,180 |
| &emsp;f/2 or faster | 33 | 28 | 5 | 5 to 17 | 1 to 152 |
| &emsp;f/2 to f/4 | 252 | 94 | 158 | 2 to 30 | 1 to 588 |
| &emsp;slower than f/4 | 119 | 82 | 37 | 5 to 27 | 8.5 to 1,180 |
| **Infrared** | 11 | 0 | 11 | 3 to 7 | 1.5 to 190 |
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
| even aspheres | 10,776 |
| odd aspheres | 1,147 |
| conics | 148 |
| freeform polynomials | 5 |
| cylinders and toroids | 5 |
| diffractive surfaces or gratings | 10 |
| gradient index | 2 |
| mirrors | 25 |
| tilted or decentered parts | 16 |
| several zoom or focus positions | 4,170 |
| object at a finite distance | 317 |
| infrared, beyond 2 um | 13 |
| extreme ultraviolet | 3 |

How they were read: 13,506 by a program from patent tables, 77 from the LensLibrary, 28 by an AI from the source.

<!-- end of lenses -->

[catalog/designs.csv](catalog/designs.csv) lists every lens with its main data. Start there to find one
by type, focal length, F-number, field or owner. Most lenses were read by a program, as the header
of each file says. A second AI then compared every lens with its source and corrected half of
them. [catalog/checked.csv](catalog/checked.csv) has the result for each one.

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

Every lens has a model in each package. The model calculates the numbers that the source
prints, and they are compared.

<!-- results -->

| package | lenses | values | match | miss | not supported | misses caused by the package |
|---|---:|---:|---:|---:|---:|---:|
| [Optiland 0.7.1](benchmarks/optiland/0.7.1/SUMMARY.md) | 13567 | 63363 | 60052 | 3311 | 0 | 275 |
| [RayOptics 0.9.12](benchmarks/rayoptics/0.9.12/SUMMARY.md) | 13567 | 63363 | 60180 | 3154 | 29 | 124 |

Matching values by kind of lens:

| lenses with | [Optiland 0.7.1](benchmarks/optiland/0.7.1/SUMMARY.md) | [RayOptics 0.9.12](benchmarks/rayoptics/0.9.12/SUMMARY.md) |
|---|---|---|
| spheres only | 5214 of 5563 | 5213 of 5563 |
| aspheres | 54794 of 57748 | 54947 of 57748 |
| several zoom or focus positions | 22292 of 23327 | 22306 of 23327 |
| a field of 90 degrees or more | 9399 of 9711 | 9410 of 9711 |
| cylinders or toroids | 12 of 14 | 12 of 14 |
| diffractive surfaces or gratings | 14 of 15 | 11 of 13 |
| gradient index | 5 of 7 | not supported |
| mirrors | 67 of 77 | 49 of 56 |
| tilted or decentered parts | 27 of 29 | 9 of 9 |
| freeform surfaces | 15 of 19 | not supported |

<!-- end of results -->

A miss does not mean that the package is wrong. Most come from too few digits, missing information
or mistakes in the source. The page of each package names every miss and its cause.

## How it is organized

- `designs/`: the lenses. [FORMAT.md](FORMAT.md) describes the files.
- `catalog/`: the list of lenses, the list of all patents and papers that were examined, with the
  reason if one can't be used, the lenses that several sources share, and the result of the second
  check of every lens.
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
