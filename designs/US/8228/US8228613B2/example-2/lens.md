# Projection zoom lens, 15 elements, 9.77 to 12.7 mm, f/1.7 to 1.83

- lens: US8228613B2/example-2
- source: US8228613B2
- example: Example 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.77 to 12.7
- f_number: 1.7 to 1.83
- half_field_deg: 48.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Wide-angle projection zoom lens and projection
type display apparatus". It has 15 elements with 4 aspheric surfaces. The focal length is 9.77 to
12.7 mm at f/1.7 to 1.83, with a half field of 48.4 degrees. The table gives 3 positions.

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
| 1 | 9.77 | 1.7 | 48.4 | 21.906 | 8.857 | 9.373 | 0.5 | -0.02495487 |
| 2 | not given | not given | not given | 16.452 | 12.047 | 5.905 | 6.236 | -0.0710089 |
| 3 | 12.7 | 1.83 | not given | 12.181 | 15.868 | 1 | 11.594 | -0.1170593 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 230.9465 | 5.8 | 1.491 / 57.6 | asphere |
| 2 | 54.0935 | 17.259 | air | asphere |
| 3 | 238.4338 | 1.64 | 1.79952 / 42.2 |  |
| 4 | 21.7971 | 13.071 | air |  |
| 5 | -53.0745 | 1.672 | 1.48749 / 70.2 |  |
| 6 | 48.1734 | 4.756 | air |  |
| 7 | 202.1564 | 4.723 | 1.834 / 37.2 |  |
| 8 | -77.3787 | 1.997 | air |  |
| 9 | 49.0895 | 3.4 | 1.491 / 57.6 | asphere |
| 10 | 33.8425 | d10 | air | asphere |
| 11 | 50.7372 | 4.558 | 1.71747 / 52.6 |  |
| 12 | -117.0663 | 0.419 | air |  |
| 13 | 45.6639 | 2.416 | 1.71514 / 29.2 |  |
| 14 | 130.259 | d14 | air |  |
| 15 | -131.4544 | 1.4 | 1.71409 / 53.9 |  |
| 16 | 19.9216 | 0.5 | air |  |
| 17 | 20.6205 | 5.803 | 1.48527 / 70.6 |  |
| 18 | -89.2866 | d18 | air |  |
| 19 | 33.6368 | 1.14 | 1.80518 / 25.4 |  |
| 20 | 22.007 | 1.452 | air |  |
| 21 | 99.7417 | 8.158 | 1.48749 / 70.2 |  |
| 22 | -14.6961 | 2.08 | 1.834 / 37.2 |  |
| 23 | 66.137 | 4.59 | 1.497 / 81.6 |  |
| 24 | -34.7339 | 0.2 | air |  |
| 25 | 121.328 | 8.135 | 1.497 / 81.6 |  |
| 26 | -24.1755 | d26 | air |  |
| 27 | 56.2265 | 4.388 | 1.80497 / 45.6 |  |
| 28 | -200.5265 | 12.74 | air |  |
| 29 | infinity | 25.5 | 1.51633 / 64.1 | plane plate |
| 30 | infinity | d30 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.7372868E-06 | -5.284108E-09 | 3.4205977E-12 | -1.2503911E-15 | 2.442381E-19 |
| 2 | 0 | 4.1677379E-06 | -3.7306393E-09 | -2.0495206E-12 | 2.2969719E-15 | -5.5992772E-19 |
| 9 | 0 | -2.5830702E-05 | 3.4050162E-08 | -2.9149668E-11 | 1.4327304E-14 | 1.9470022E-17 |
| 10 | 0 | -2.8375183E-05 | 3.4221005E-08 | -2.05353E-11 | -4.2708917E-14 | 1.0059607E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.77 | mm | 0.0391 | printed | Table 3 |
| f_3 | focal length | position 3 | 12.7 | mm | 0.0508 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
