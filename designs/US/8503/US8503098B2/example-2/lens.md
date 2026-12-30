# Projection zoom lens, 9 elements, 0.9952 to 1.0947 mm, f/1.7 to 1.75

- lens: US8503098B2/example-2
- source: US8503098B2
- example: Example 2, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 0.9952 to 1.0947
- f_number: 1.7 to 1.75
- half_field_deg: 28.45 to 26.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Fujifilm from the patent "Zoom lens for projection and projection-type
display apparatus". It has 9 elements with 2 aspheric surfaces. The focal length is 0.9952 to 1.0947
mm at f/1.7 to 1.75, with a half field of 28.45 to 26.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.7 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d21 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9952 | 1.7 | 28.45 | 0.5988 | 0.255 | 0.0381 | 0.001412701 | 160.43 |
| 2 | not given | not given | not given | 0.4712 | 0.2707 | 0.1499 | 0.001267512 | 160.43 |
| 3 | 1.0947 | 1.75 | 26.25 | 0.3515 | 0.2942 | 0.2461 | 0.001138458 | 160.43 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.093 | 0.2292 | 1.491 / 57.5 | asphere |
| 2 | 7.65 | 0.4103 | air | asphere |
| 3 | 12.751 | 0.0917 | 1.51633 / 64.1 |  |
| 4 | 1.299 | d4 | air |  |
| 5 | 10.481 | 0.2026 | 1.84666 / 23.8 |  |
| 6 | -10.717 | 1.1758 | air |  |
| 7 | infinity | 0.3438 | air |  |
| 8 | 1.385 | 0.2606 | 1.670029 / 47.2 |  |
| 9 | -6.841 | d9 | air |  |
| 10 | 1.841 | 0.0764 | 1.581439 / 40.7 |  |
| 11 | 0.899 | 0.3833 | air |  |
| 12 | -0.789 | 0.0993 | 1.8 / 29.8 |  |
| 13 | 2.508 | 0.435 | 1.497 / 81.5 |  |
| 14 | -1.028 | 0.0153 | air |  |
| 15 | 5.507 | 0.3416 | 1.6779 / 55.3 |  |
| 16 | -1.931 | d16 | air |  |
| 17 | 2.134 | 0.2361 | 1.622992 / 58.2 |  |
| 18 | 191.057 | 0.5791 | air |  |
| 19 | infinity | 1.505 | 1.51633 / 64.1 | plane plate |
| 20 | infinity | 0.1452 | 1.45846 / 67.9 | plane plate |
| 21 | infinity | d21 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.747111E-02 | 1.570633E-01 | 6.558479E-02 | -8.217131E-02 | -4.970768E-02 | 4.790161E-02 | 5.961544E-03 | -3.836974E-03 |
| 2 | 0 | 6.877835E-02 | 1.510939E-01 | 6.363136E-02 | 7.09524E-03 | -1.181551E-02 | -4.111874E-02 | -5.816036E-02 | 8.522348E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.9952 | mm | 0.00398 | printed | Table 2 |
| f_3 | focal length | position 3 | 1.0947 | mm | 0.00438 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
