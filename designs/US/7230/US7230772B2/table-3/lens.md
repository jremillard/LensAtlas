# Zoom lens, 15 elements, 12.30 to 34.50 mm, f/3.6 to 5.6

- lens: US7230772B2/table-3
- source: US7230772B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.30 to 34.50
- f_number: 3.6 to 5.6
- half_field_deg: 50.7 to 22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 15 elements
and 3 aspheric surfaces. The focal length is 12.30 to 34.50 mm at f/3.6 to 5.6, with a half field of
50.7 to 22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 12.30 | 3.6 | 50.7 | 34.57 | 2.2 | 7.7 | 37.903295 |
| 2 | 20.00 | 4.1 | 35.3 | 13.91 | 6.34 | 6.28 | 45.762649 |
| 3 | 34.50 | 5.6 | 22 | 2.5 | 16.33 | 2.2 | 57.81296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.699 | 1.5 | 1.804 / 46.6 | element 1 |
| 2 | 26.405 | 3.24 | air | asphere |
| 3 | 50 | 1.5 | 1.70885 / 55.4 | element 2 |
| 4 | 22.384 | 12.23 | air |  |
| 5 | -1373.625 | 1.8 | 1.6 / 62 | element 3 |
| 6 | 35.996 | 1.6 | air | asphere |
| 7 | 40.052 | 3 | 1.84697 / 23.9 | element 4 |
| 8 | 93.006 | d8 | air |  |
| 9 | 49.975 | 1 | 1.80518 / 25.4 | element 5 |
| 10 | 33.006 | 2.72 | 1.48749 / 70.2 | element 6 |
| 11 | 528.516 | 0.1 | air |  |
| 12 | 22.025 | 3.64 | 1.516 / 53.3 | element 7 |
| 13 | -17.554 | 1 | 1.76469 / 31.4 | element 8 |
| 14 | -35.253 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | -27.88 | 2.4 | 1.84014 / 24.1 | element 9 |
| 17 | -11.234 | 1 | 1.7725 / 48.5 | element 10 |
| 18 | 26.935 | 0 | air |  |
| 19 | 24.347 | 1.9 | 1.60839 / 37.1 | element 11 |
| 20 | 103.507 | d20 | air |  |
| 21 | 139.405 | 4.18 | 1.56907 / 71.3 | element 12 |
| 22 | -16.041 | 0.1 | air | asphere |
| 23 | -21.792 | 4.48 | 1.48749 / 70.2 | element 13 |
| 24 | -11.77 | 1 | 1.80518 / 25.4 | element 14 |
| 25 | -30.176 | 0.1 | air |  |
| 26 | 377.351 | 2.74 | 1.67447 / 55.2 | element 15 |
| 27 | -46.476 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.4359e-05 | 2.0991e-08 | -2.3627e-11 | -7.2657e-15 |
| 6 | 0 | 2.0405e-05 | -1.1869e-07 | 3.9686e-10 | -7.1209e-13 |
| 22 | 0 | 9.7953e-06 | 3.6036e-08 | -3.437e-10 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.30 | mm | 0.0492 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 20.00 | mm | 0.08 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 34.50 | mm | 0.138 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9 | mm | 0.152 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.76 | mm | 0.183 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 57.8 | mm | 0.231 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 1.5 in front of its surface 15. It is surface 15 here, so
  the later surfaces have a number that is higher by one than in the patent.
