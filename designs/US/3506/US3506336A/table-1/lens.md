# Camera lens, 8 elements, 100 mm

- lens: US3506336A/table-1
- source: US3506336A
- example: Table 1, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "WIDE ANGLE LENS SYSTEM". It has 8 elements with spherical surfaces
only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 11.43 behind surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 450 | 7 | 1.58913 / 61.2 | element 1 |
| 2 | 80.137 | 47 | air |  |
| 3 | -2300 | 10 | 1.762 / 40.3 | element 2 |
| 4 | -292.234 | 2 | air |  |
| 5 | 95.7 | 18 | 1.77252 / 49.6 | element 3 |
| 6 | -707.468 | 1 | air |  |
| 7 | 80 | 8 | 1.53172 / 48.9 | element 4 |
| 8 | 84.488 | 18 | air |  |
| 9 | -91.5 | 6.5 | 1.74077 / 27.7 | element 5 |
| 10 | 98.025 | 8 | air |  |
| 11 | 1000 | 4 | 1.834 / 37.2 | element 6 |
| 12 | 71 | 19 | 1.77252 / 49.6 | element 7 |
| 13 | -89.354 | 0.5 | air |  |
| 14 | -600 | 10 | 1.77252 / 49.6 | element 8 |
| 15 | -110.648 | 103.9618 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003506336_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 13: 0.5 here, 0.571429 there.
