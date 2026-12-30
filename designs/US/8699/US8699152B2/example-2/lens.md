# Projection zoom lens, 17 elements, 1 to 1.86 mm

- lens: US8699152B2/example-2
- source: US8699152B2
- example: Example 2, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.86
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Projection zoom lens and projection display
apparatus". It has 17 elements with spherical surfaces only. The focal length is 1 to 1.86 mm, with
a half field of 38.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/2.8 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d18 | d21 | d30 | d34 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | not given | 38.1 | 1.006 | 2.187 | 0.17 | 0.891 | 0.192 | -0.001064694 | 283.765 |
| 2 | 1.44 | not given | not given | 0.478 | 1.252 | 1.385 | 0.32 | 1.008 | -0.001152316 | 407.202 |
| 3 | 1.86 | not given | not given | 0.374 | 0.033 | 1.81 | 0.3 | 1.927 | -0.003265208 | 526.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.736 | 0.132 | 1.8052 / 25.42 |  |
| 2 | 2.262 | 0.388 | air |  |
| 3 | 4.051 | 0.425 | 1.7725 / 49.60 |  |
| 4 | 65.47 | 0.009 | air |  |
| 5 | 3.465 | 0.098 | 1.7725 / 49.60 |  |
| 6 | 1.596 | 0.4 | air |  |
| 7 | 9.85 | 0.085 | 1.7725 / 49.60 |  |
| 8 | 2.346 | 0.335 | air |  |
| 9 | -5.925 | 0.077 | 1.7292 / 54.68 |  |
| 10 | 6.361 | d10 | air |  |
| 11 | -3.83 | 0.082 | 1.5163 / 64.14 |  |
| 12 | 7.234 | 0.293 | 1.834 / 37.16 |  |
| 13 | -6.248 | 0.009 | air |  |
| 14 | 4.978 | 0.086 | 1.7283 / 28.46 |  |
| 15 | 1.448 | 0.691 | 1.738 / 32.26 |  |
| 16 | -7.355 | d16 | air |  |
| 17 | 3.659 | 0.218 | 1.7292 / 54.68 |  |
| 18 | -25.269 | d18 | air |  |
| 19 | infinity | 0.085 | air | stop |
| 20 | -3.12 | 0.051 | 1.5174 / 52.43 |  |
| 21 | -32.006 | d21 | air |  |
| 22 | 19.71 | 0.056 | 1.699 / 30.05 |  |
| 23 | 2.119 | 0.04 | air |  |
| 24 | 3.658 | 0.281 | 1.497 / 81.61 |  |
| 25 | -1.633 | 0.068 | air |  |
| 26 | -1.13 | 0.06 | 1.804 / 46.57 |  |
| 27 | 4.215 | 0.38 | 1.497 / 81.61 |  |
| 28 | -1.666 | 0.009 | air |  |
| 29 | 9.572 | 0.46 | 1.497 / 81.61 |  |
| 30 | -1.61 | d30 | air |  |
| 31 | 8.982 | 0.226 | 1.744 / 44.78 |  |
| 32 | -6.607 | 0.313 | air |  |
| 33 | infinity | 3.409 | 1.5163 / 64.14 | plane plate |
| 34 | infinity | d34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 2 |
| f_2 | focal length | position 2 | 1.44 | mm | 0.00576 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.86 | mm | 0.00744 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The patent prints 0.438, 0.463 and 0.510 as diameters of the variable aperture at the three
  positions. They give the same F-number at every position, as the text says: F/5.6 if they are
  diameters, F/2.8 if they are radii. In US8179607B2, a patent of the same company with an F-number,
  the printed values are radii, so F/2.8 is likely.
- The table was read by an AI from the text of the patent and traced before it was taken.
