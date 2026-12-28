# Wide-angle lens, 7 elements, 2.002 mm

- lens: US12287533B2/table-17
- source: US12287533B2
- example: Table 17, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.002
- f_number: not given
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NINGBO SUNNY AUTOMOTIVE OPTECH CO., LTD from the patent "Optical lens assembly
and imaging device". It has 7 elements and 7 aspheric surfaces. The focal length is 2.002 mm, with a
half field of 99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.7265 | 1.1 | 1.76 / 49.6 | element 1 |
| 2 | 5.7077 | 3.1997 | air |  |
| 3 | 15.8137 | 0.82 | 1.7 / 54.57 | element 2, asphere |
| 4 | 3.1668 | 3.0755 | air | asphere |
| 5 | -4.6535 | 3 | 1.59 / 62.25 | element 3, asphere |
| 6 | -50.8287 | 0.4902 | air | asphere |
| 7 | 3.6532 | 2.3 | 1.62 / 63.41 | element 4, asphere |
| 8 | -8.0919 | 0.0181 | air | asphere |
| 9 | infinity | 0.4594 | air | stop in the patent, stop |
| 10 | 10.4424 | 4.55 | 1.51 / 81.59 | element 5 |
| 11 | -2.3503 | 1.3 | 1.78 / 25.72 | element 6 |
| 12 | 12.3138 | 2.5 | 1.59 / 61.25 | element 7 |
| 13 | -3.0649 | 0.1481 | air | asphere |
| 14 | infinity | 0.55 | 1.52 / 64.21 |  |
| 15 | infinity | 2.0662 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -3.107 | 8.5434E-05 | 2.2651E-05 | -4.3677E-07 | 2.6059E-10 | -2.2678E-11 |
| 4 | -0.0065 | -3.2602E-03 | 2.5001E-04 | -3.2921E-05 | 1.4972E-06 | 3.2952E-08 |
| 5 | -5.9622 | -8.6137E-03 | 5.8817E-04 | -1.4404E-04 | 6.1391E-06 | -2.1499E-07 |
| 6 | 270 | -2.3989E-04 | -2.6702E-04 | 1.4565E-05 | -1.4971E-06 | 3.5398E-08 |
| 7 | -0.5416 | 2.8151E-04 | 2.1042E-04 | 5.1514E-06 | 3.1967E-06 | 1.2266E-07 |
| 8 | -18.4 | 9.704E-04 | 9.141E-04 | -6.3571E-05 | 1.3067E-05 | 1.1287E-06 |
| 13 | -2.55 | -1.1704E-03 | -1.8739E-04 | 4.9203E-05 | -6.1238E-07 | 2.5049E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.0016 | mm | 0.00801 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
