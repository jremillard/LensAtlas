# Camera lens, 7 elements, 100 mm, f/4

- lens: US3410632A/table-2
- source: US3410632A
- example: Table 2, page 5 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 37.5
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens from the patent "Wide-angle objective with negative front component and multilens
positive component". It has 7 elements with spherical surfaces only. The focal length is 100 mm at
f/4, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 5.306 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.46 | 15.7 | 1.62287 / 60.06 | element 1 |
| 2 | infinity | 0.35 | air |  |
| 3 | 313.89 | 6.28 | 1.51871 / 63.96 | element 2 |
| 4 | 37.09 | 40.47 | air |  |
| 5 | 378.93 | 17.44 | 1.70586 / 40.87 | element 3 |
| 6 | -209.46 | 0.35 | air |  |
| 7 | 54.12 | 17.79 | 1.70189 / 38.38 | element 4 |
| 8 | 52.69 | 9.42 | air |  |
| 9 | -94.38 | 2.79 | 1.70442 / 34.67 | element 5 |
| 10 | 44.8 | 12.21 | 1.62287 / 60.06 | element 6 |
| 11 | -63.29 | 0.35 | air |  |
| 12 | -302.86 | 6.98 | 1.6966 / 53.18 | element 7 |
| 13 | -80.32 | 130.3529 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003410632_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 4: 37.09 here, 39.0714 there.
