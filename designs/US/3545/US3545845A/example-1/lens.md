# Camera lens, 9 elements, 100 mm, f/3.5

- lens: US3545845A/example-1
- source: US3545845A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "COMPACT WIDE ANGLE OBJECTIVE LENS SYSTEM WITH LONG BACK FOCAL
LENGTH". It has 9 elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a
half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 221 | 10 | 1.51633 / 64.1 | element 1 |
| 2 | 109.6 | 24 | air |  |
| 3 | 228 | 23.5 | 1.8363 / 30.4 | element 2 |
| 4 | 2495.6 | 0.5 | air |  |
| 5 | 133.5 | 7.5 | 1.62041 / 60.3 | element 3 |
| 6 | 43.6 | 35 | air |  |
| 7 | -110 | 35 | 1.51633 / 64.1 | element 4 |
| 8 | -138.1 | 0.5 | air |  |
| 9 | 179 | 20 | 1.5569 / 48.5 | element 5 |
| 10 | -247.9 | 5 | air |  |
| 11 | 68.5 | 22 | 1.56883 / 56 | element 6 |
| 12 | -116 | 4.5 | 1.69895 / 30 | element 7 |
| 13 | 63.1 | 11 | air |  |
| 14 | -124.5 | 10 | 1.58487 / 53 | element 8 |
| 15 | -73.4 | 0.5 | air |  |
| 16 | infinity | 9.5 | 1.56732 / 42.8 | element 9 |
| 17 | -106.4 | 147.9035 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003545845_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 98.565. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 98.5649). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
