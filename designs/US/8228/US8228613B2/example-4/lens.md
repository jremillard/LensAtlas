# Projection zoom lens, 15 elements, 9.77 to 12.55 mm, f/1.7 to 1.79

- lens: US8228613B2/example-4
- source: US8228613B2
- example: Example 4, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.77 to 12.55
- f_number: 1.7 to 1.79
- half_field_deg: 48.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Wide-angle projection zoom lens and projection
type display apparatus". It has 15 elements with 4 aspheric surfaces. The focal length is 9.77 to
12.55 mm at f/1.7 to 1.79, with a half field of 48.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d10 | d14 | d18 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.77 | 1.7 | 48.4 | 21.023 | 7.398 | 7.356 | 0.5 | 0.1094493 |
| 2 | not given | not given | not given | 15.752 | 10.257 | 4.412 | 5.843 | 0.07112169 |
| 3 | 12.55 | 1.79 | not given | 12.483 | 12.964 | 1 | 9.84 | 0.04273145 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.6009 | 5.8 | 1.491 / 57.6 | asphere |
| 2 | 53.2898 | 17.672 | air | asphere |
| 3 | 277.9984 | 1.64 | 1.7859 / 44.2 |  |
| 4 | 20.3011 | 12.08 | air |  |
| 5 | -57.183 | 1.617 | 1.48749 / 70.2 |  |
| 6 | 49.5603 | 1.983 | air |  |
| 7 | 104.483 | 3.898 | 1.834 / 37.2 |  |
| 8 | -106.9864 | 2.46 | air |  |
| 9 | 50.7263 | 3.4 | 1.491 / 57.6 | asphere |
| 10 | 36.7131 | d10 | air | asphere |
| 11 | 48.2046 | 4.823 | 1.83481 / 42.7 |  |
| 12 | -147.5374 | 0.451 | air |  |
| 13 | 51.2213 | 2.92 | 1.74077 / 27.8 |  |
| 14 | 127.4922 | d14 | air |  |
| 15 | -97.8312 | 1.4 | 1.713 / 53.9 |  |
| 16 | 23.8908 | 0.112 | air |  |
| 17 | 25.2796 | 3.452 | 1.48749 / 70.2 |  |
| 18 | -130.1543 | d18 | air |  |
| 19 | 41.6582 | 1.14 | 1.84666 / 23.8 |  |
| 20 | 23.7308 | 0.723 | air |  |
| 21 | 50.0057 | 10.286 | 1.48749 / 70.2 |  |
| 22 | -13.7027 | 1.64 | 1.834 / 37.2 |  |
| 23 | 105.9616 | 5.96 | 1.497 / 81.6 |  |
| 24 | -28.6139 | 0.2 | air |  |
| 25 | 180.6368 | 6.836 | 1.497 / 81.6 |  |
| 26 | -24.2011 | d26 | air |  |
| 27 | 52.3339 | 3.728 | 1.83481 / 42.7 |  |
| 28 | -1317.8137 | 12.74 | air |  |
| 29 | infinity | 25.5 | 1.51633 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.0971089E-05 | -1.1388973E-08 | 1.0761899E-11 | -5.7168138E-15 | 1.4813578E-18 |
| 2 | 0 | 8.4521747E-06 | -1.2723925E-08 | 8.7750655E-12 | -4.1195975E-15 | 8.5365947E-19 |
| 9 | 0 | -2.5423272E-05 | 3.5322947E-08 | -2.4040329E-11 | -2.8386416E-13 | 8.4600663E-16 |
| 10 | 0 | -2.6418329E-05 | 3.5829905E-08 | -6.2485432E-11 | -1.6291137E-13 | 7.9802341E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.77 | mm | 0.0391 | printed | Table 7 |
| f_3 | focal length | position 3 | 12.55 | mm | 0.0502 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
