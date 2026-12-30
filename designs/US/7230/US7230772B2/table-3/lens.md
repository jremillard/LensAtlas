# Zoom lens, 15 elements, 12.3 mm, f/3.6

- lens: US7230772B2/table-3
- source: US7230772B2
- example: Table 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.3
- f_number: 3.6
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 15 elements
and 3 aspheric surfaces. The focal length is 12.3 mm at f/3.6, with a half field of 50.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.2 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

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
| 8 | 93.006 | 34.57 | air |  |
| 9 | 49.975 | 1 | 1.80518 / 25.4 | element 5 |
| 10 | 33.006 | 2.72 | 1.48749 / 70.2 | element 6 |
| 11 | 528.516 | 0.1 | air |  |
| 12 | 22.025 | 3.64 | 1.516 / 53.3 | element 7 |
| 13 | -17.554 | 1 | 1.76469 / 31.4 | element 8 |
| 14 | -35.253 | 3.7 | air |  |
| 15 | -27.88 | 2.4 | 1.84014 / 24.1 | element 9 |
| 16 | -11.234 | 1 | 1.7725 / 48.5 | element 10 |
| 17 | 26.935 | 0 | air |  |
| 18 | 24.347 | 1.9 | 1.60839 / 37.1 | element 11 |
| 19 | 103.507 | 7.7 | air |  |
| 20 | 139.405 | 4.18 | 1.56907 / 71.3 | element 12 |
| 21 | -16.041 | 0.1 | air | asphere |
| 22 | -21.792 | 4.48 | 1.48749 / 70.2 | element 13 |
| 23 | -11.77 | 1 | 1.80518 / 25.4 | element 14 |
| 24 | -30.176 | 0.1 | air |  |
| 25 | 377.351 | 2.74 | 1.67447 / 55.2 | element 15 |
| 26 | -46.476 | 37.903295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.4359E-05 | 2.0991E-08 | -2.3627E-11 | -7.2657E-15 |
| 6 | 0 | 2.0405E-05 | -1.1869E-07 | 3.9686E-10 | -7.1209E-13 |
| 21 | 0 | 9.7953E-06 | 3.6036E-08 | -3.437E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.3 | mm | 0.051 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.9 | mm | 0.152 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
