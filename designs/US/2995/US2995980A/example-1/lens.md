# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2995980A/example-1
- source: US2995980A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Triplet objective for optical apparatus". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 3.69 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.65 | 6.7 | 1.691 / 54.8 | element 1 |
| 2 | -267.94 | 7 | air |  |
| 3 | -49.04 | 5.4 | 1.7552 / 27.5 | element 2 |
| 4 | -26.71 | 3 | 1.6398 / 34.6 | element 3 |
| 5 | 34.87 | 4.8 | air |  |
| 6 | -1326.67 | 3 | 1.62588 / 35.6 | element 4 |
| 7 | 29.16 | 9.27 | 1.744 / 44.9 | element 5 |
| 8 | -49.93 | 84.7428 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002995980_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 101.88. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: radius of surface 1: 44.65 here, 44.0548 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 101.879). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
