# Camera lens, 6 elements, 13 mm, f/2.88

- lens: US12345857B2/example-1
- source: US12345857B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13
- f_number: 2.88
- half_field_deg: 31.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 6 elements and 6 aspheric surfaces. The focal length is 13 mm at f/2.88, with a half field of
31.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2.88 (focal length divided by entrance pupil diameter).
- Half field: 31.02 degrees.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.027 | 0.71 | 1.80400 / 46.5 | element 1 |
| 2 | 13.112 | 0.91 | air |  |
| 3 | 5.762 | 0.88 | 1.90043 / 37.4 | element 2 |
| 4 | 276.886 | 0.22 | 1.76182 / 26.5 | element 3 |
| 5 | 4.087 | 2.12 | air |  |
| 6 | -8.544 | 0.66 | 1.67070 / 19.3 | element 4, asphere |
| 7 | -25.539 | 0.54 | air | asphere |
| 8 | -7.071 | 1.28 | 1.63560 / 23.9 | element 5, asphere |
| 9 | -5.018 | 0.48 | air | asphere |
| 10 | 7.499 | 1.9 | 1.53500 / 56.0 | element 6, asphere |
| 11 | 9.164 | 5.59523 | air | asphere |
| 12 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.30571E-02 | 1.07357E-03 | 1.1391E-06 | -3.23336E-06 | -1.01049E-06 | 0 |
| 7 | 0 | -1.05055E-02 | 1.04691E-03 | -3.89159E-05 | -5.44432E-07 | 2.59956E-08 | 0 |
| 8 | 0 | 8.11468E-03 | -6.75729E-04 | 3.07488E-05 | -1.29401E-07 | -2.06278E-08 | 0 |
| 9 | 0 | 3.89314E-03 | 1.26901E-04 | -2.57098E-05 | 1.67415E-06 | -3.5022E-08 | 0 |
| 10 | 0 | -6.73863E-03 | 2.57932E-04 | -4.04258E-06 | -1.83896E-08 | 1.37821E-09 | -1.37275E-11 |
| 11 | 0 | -6.31402E-03 | 2.43612E-04 | -8.06405E-06 | 1.82462E-07 | -2.06718E-09 | 7.8347E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13 | mm | 0.112 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 11.82 for the last distance. There the rays do not meet: they come together
  5.6506 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 4, 5, 6, 7,
  8, 9, 10, 11, 12.
