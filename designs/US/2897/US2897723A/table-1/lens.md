# Camera lens, 6 elements, 1 mm

- lens: US2897723A/table-1
- source: US2897723A
- example: Table 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective for taking or projection". It has 6 elements
with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.132 behind surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.66834 | 0.01 | 1.74796 / 44.9 | element 1 |
| 2 | 1.5399 | 0.001 | air |  |
| 3 | 0.39242 | 0.16 | 1.69368 / 55.1 | element 2 |
| 4 | -3.5481 | 0.0237 | 1.65533 / 38.6 | element 3 |
| 5 | 0.2476 | 0.262 | air |  |
| 6 | -0.33982 | 0.02 | 1.76167 / 27.8 | element 4 |
| 7 | 1 | 0.118 | 1.70594 / 41.2 | element 5 |
| 8 | -0.45973 | 0.009 | air |  |
| 9 | 1.5399 | 0.22 | 1.74796 / 44.9 | element 6 |
| 10 | -0.81752 | 0.6176 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02897723-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 0.01 here, 0.06 there; index of
  surface 1: 1.74796 here, 1.744 or 1.744 there; index of surface 3: 1.69368 here, 1.6968 there;
  index of surface 7: 1.70594 here, 1.70154 there; index of surface 9: 1.74796 here, 1.744 or 1.744
  there.
