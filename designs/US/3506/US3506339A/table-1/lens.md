# Camera lens, 7 elements, 100 mm, f/3.5

- lens: US3506339A/table-1
- source: US3506339A
- example: Table 1, page 4 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 37.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "COMPACT RETROFOCUS WIDE ANGLE OBJECTIVE LENS SYSTEM". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
37.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 9.746 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 19.05 | 1.67003 / 47.2 | element 1 |
| 2 | 6899.728 | 0.53 | air |  |
| 3 | 82 | 4.2 | 1.62041 / 60.3 | element 2 |
| 4 | 42.739 | 33.7 | air |  |
| 5 | -180 | 57 | 1.6516 / 58.5 | element 3 |
| 6 | -197.913 | 0.5 | air |  |
| 7 | 80 | 14 | 1.72 / 42 | element 4 |
| 8 | -725.315 | 14.5 | air |  |
| 9 | -74 | 2 | 1.69895 / 30 | element 5 |
| 10 | 112.6 | 6 | air |  |
| 11 | -270 | 7 | 1.62041 / 60.3 | element 6 |
| 12 | -54.31 | 0.3 | air |  |
| 13 | -1000 | 6 | 1.62041 / 60.3 | element 7 |
| 14 | -107.077 | 135.5554 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003506339_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
