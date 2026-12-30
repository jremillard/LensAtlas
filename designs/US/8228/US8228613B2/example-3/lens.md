# Projection zoom lens, 16 elements, 9.77 to 12.64 mm, f/1.7 to 1.87

- lens: US8228613B2/example-3
- source: US8228613B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.77 to 12.64
- f_number: 1.7 to 1.87
- half_field_deg: 48.35
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Wide-angle projection zoom lens and projection
type display apparatus". It has 16 elements with 4 aspheric surfaces. The focal length is 9.77 to
12.64 mm at f/1.7 to 1.87, with a half field of 48.35 degrees. The table gives 3 positions.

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
| 1 | 9.77 | 1.7 | 48.35 | 23.335 | 8.503 | 8.528 | 0.5 | 0.1111228 |
| 2 | not given | not given | not given | 17.496 | 11.427 | 5.442 | 6.5 | 0.07408776 |
| 3 | 12.64 | 1.87 | not given | 13.051 | 14.926 | 1 | 11.897 | 0.04029306 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250.9682 | 5.8 | 1.491 / 57.6 | asphere |
| 2 | 54.3304 | 16.285 | air | asphere |
| 3 | 289.4217 | 1.64 | 1.79952 / 42.2 |  |
| 4 | 22.8386 | 13.894 | air |  |
| 5 | -52.5884 | 1.668 | 1.48749 / 70.2 |  |
| 6 | 49.4984 | 4.352 | air |  |
| 7 | 143.5493 | 5.197 | 1.834 / 37.2 |  |
| 8 | -79.0142 | 2.514 | air |  |
| 9 | 58.7539 | 3.4 | 1.491 / 57.6 | asphere |
| 10 | 35.4363 | d10 | air | asphere |
| 11 | 50.8707 | 4.666 | 1.71467 / 52.6 |  |
| 12 | -124.4893 | 0.417 | air |  |
| 13 | 44.7495 | 2.649 | 1.74328 / 27.8 |  |
| 14 | 118.6956 | d14 | air |  |
| 15 | -125.2225 | 1.4 | 1.71296 / 53.9 |  |
| 16 | 19.9689 | 0.5 | air |  |
| 17 | 20.403 | 6.046 | 1.48744 / 70.3 |  |
| 18 | -79.6796 | d18 | air |  |
| 19 | 32.7472 | 1.14 | 1.84666 / 23.8 |  |
| 20 | 21.9464 | 1.33 | air |  |
| 21 | 75.5232 | 5.445 | 1.48749 / 70.2 |  |
| 22 | -14.7996 | 1.54 | 1.834 / 37.2 |  |
| 23 | -74.9823 | 1.517 | air |  |
| 24 | -45.5751 | 1.54 | 1.834 / 37.2 |  |
| 25 | 84.5007 | 4.878 | 1.497 / 81.6 |  |
| 26 | -28.798 | 0.2 | air |  |
| 27 | 113.736 | 6.862 | 1.497 / 81.6 |  |
| 28 | -25.7468 | d28 | air |  |
| 29 | 55.7885 | 4.366 | 1.80498 / 45.6 |  |
| 30 | -217.5201 | 12.74 | air |  |
| 31 | infinity | 25.5 | 1.51633 / 64.1 | plane plate |
| 32 | infinity | d32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.8029935E-06 | -5.2819701E-09 | 3.3618896E-12 | -1.2136942E-15 | 2.3568854E-19 |
| 2 | 0 | 4.0133673E-06 | -3.3369476E-09 | -2.9878183E-12 | 2.9973137E-15 | -7.2897925E-19 |
| 9 | 0 | -2.5999802E-05 | 3.215193E-08 | -4.1716969E-11 | 6.9999815E-14 | -5.6763886E-17 |
| 10 | 0 | -2.8364225E-05 | 2.9684241E-08 | -1.6737442E-11 | -1.6387514E-14 | 4.185269E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.77 | mm | 0.0391 | printed | Table 5 |
| f_3 | focal length | position 3 | 12.64 | mm | 0.0506 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
