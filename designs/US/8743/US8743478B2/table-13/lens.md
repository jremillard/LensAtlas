# Miniature camera lens, 5 elements, 4.48 mm, f/3.22

- lens: US8743478B2/table-13
- source: US8743478B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 3.22
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.48 mm at f/3.22, with a half field of
28.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.708317 | 0.562 | 1.544 / 55.9 | element 1, asphere |
| 2 | -58.91767 | 0.073 | air | asphere |
| 3 | infinity | 0.074 | air | stop |
| 4 | 8.998329 | 0.382 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.001436 | 0.209 | air | asphere |
| 6 | -7.567571 | 0.78 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.111134 | 0.304 | air | asphere |
| 8 | 35.714286 | 0.425 | 1.607 / 26.6 | element 4, asphere |
| 9 | -54.020176 | 0.59 | air | asphere |
| 10 | -12.56829 | 0.786 | 1.535 / 56.3 | element 5, asphere |
| 11 | 2.442242 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.501344 | 5.80923E-04 | 1.34203E-02 | -2.00447E-02 | 4.06848E-02 | -2.04723E-02 | 0 | 0 |
| 2 | 20 | -1.71929E-02 | 3.53134E-02 | 5.17815E-02 | -1.61866E-01 | 1.08002E-01 | 0 | 0 |
| 4 | -33.7287 | -1.44558E-01 | 1.29822E-01 | -1.90141E-01 | 3.8692E-01 | -4.36764E-01 | 0 | 0 |
| 5 | 0.638742 | -1.51931E-01 | 5.71148E-02 | -3.69484E-02 | 4.24833E-02 | 1.50909E-01 | 0 | 0 |
| 6 | 8.0494 | -9.03802E-02 | -2.40787E-01 | 5.80249E-01 | -1.41041E+00 | 1.57713E+00 | 0 | 0 |
| 7 | -2.16113 | -1.17821E-01 | -4.73365E-02 | 3.98001E-02 | -2.31086E-03 | 3.92033E-03 | 0 | 0 |
| 8 | -20 | -3.53736E-02 | -4.98915E-02 | 8.36341E-02 | -1.80145E-02 | -1.20726E-02 | 3.69488E-03 | 0 |
| 9 | 20 | -1.69724E-02 | -3.10401E-02 | 7.6111E-02 | -4.39385E-02 | 1.22644E-02 | -1.8895E-03 | 0 |
| 10 | -20 | -2.17953E-01 | 3.93066E-02 | 1.48074E-02 | -3.43509E-03 | -3.48487E-03 | -7.06487E-04 | 4.15543E-04 |
| 11 | -11.1424 | -9.99872E-02 | 2.98735E-02 | -6.86161E-03 | 6.3219E-04 | 3.29092E-05 | -2.07173E-05 | 1.55927E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.15 | mm | 0.0332 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.47 | mm | 0.284 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.76 | mm | 0.0301 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
