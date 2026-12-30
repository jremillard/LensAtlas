# Projection zoom lens, 16 elements, 9.77 to 12.69 mm, f/1.7 to 1.88

- lens: US8228613B2/example-1
- source: US8228613B2
- example: Example 1, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.77 to 12.69
- f_number: 1.7 to 1.88
- half_field_deg: 48.35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Wide-angle projection zoom lens and projection
type display apparatus". It has 16 elements with 4 aspheric surfaces. The focal length is 9.77 to
12.69 mm at f/1.7 to 1.88, with a half field of 48.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 | d18 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.77 | 1.7 | 48.35 | 21.875 | 8.987 | 9.326 | 0.5 | 0.03237419 |
| 2 | not given | not given | not given | 16.217 | 12.105 | 5.917 | 6.452 | -0.008566518 |
| 3 | 12.69 | 1.88 | not given | 11.824 | 15.909 | 1 | 11.96 | -0.0465183 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.4857 | 5.8 | 1.491 / 57.6 | asphere |
| 2 | 54.3104 | 16.311 | air | asphere |
| 3 | 272.8409 | 1.64 | 1.79952 / 42.2 |  |
| 4 | 22.7995 | 13.698 | air |  |
| 5 | -52.632 | 1.67 | 1.48749 / 70.2 |  |
| 6 | 47.3655 | 4.683 | air |  |
| 7 | 163.6437 | 5.305 | 1.834 / 37.2 |  |
| 8 | -78.1391 | 2.233 | air |  |
| 9 | 56.0901 | 3.4 | 1.491 / 57.6 | asphere |
| 10 | 35.0287 | d10 | air | asphere |
| 11 | 49.1828 | 4.921 | 1.71472 / 52.6 |  |
| 12 | -124.4484 | 0.419 | air |  |
| 13 | 46.3317 | 2.599 | 1.74407 / 27.8 |  |
| 14 | 111.3993 | d14 | air |  |
| 15 | -127.5123 | 1.4 | 1.71334 / 53.9 |  |
| 16 | 20.0425 | 0.5 | air |  |
| 17 | 20.4155 | 6.103 | 1.4873 / 70.5 |  |
| 18 | -85.8969 | d18 | air |  |
| 19 | 31.1272 | 1.14 | 1.80518 / 25.4 |  |
| 20 | 21.9262 | 1.322 | air |  |
| 21 | 74.8072 | 5.377 | 1.48749 / 70.2 |  |
| 22 | -14.6213 | 1.54 | 1.834 / 37.2 |  |
| 23 | -76.5371 | 1.638 | air |  |
| 24 | -46.6118 | 1.54 | 1.834 / 37.2 |  |
| 25 | 81.651 | 4.856 | 1.497 / 81.6 |  |
| 26 | -28.7184 | 0.2 | air |  |
| 27 | 115.3236 | 6.695 | 1.497 / 81.6 |  |
| 28 | -25.5457 | d28 | air |  |
| 29 | 54.8801 | 4.444 | 1.80498 / 45.6 |  |
| 30 | -251.7329 | 12.74 | air |  |
| 31 | infinity | 25.5 | 1.51633 / 64.1 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.7658398E-06 | -5.3631839E-09 | 3.4952277E-12 | -1.2921198E-15 | 2.5463431E-19 |
| 2 | 0 | 3.9805157E-06 | -3.6043609E-09 | -2.3889191E-12 | 2.6035371E-15 | -6.432816E-19 |
| 9 | 0 | -2.576094E-05 | 3.2744074E-08 | -3.5095364E-11 | 3.9581937E-14 | -1.9128572E-17 |
| 10 | 0 | -2.8407899E-05 | 3.1951856E-08 | -1.8871314E-11 | -2.7396853E-14 | 6.4028294E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.77 | mm | 0.0391 | printed | Table 1 |
| f_3 | focal length | position 3 | 12.69 | mm | 0.0508 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
