# Camera lens, 6 elements, 29.011 mm, f/2.88

- lens: US9465195B2/table-1
- source: US9465195B2
- example: Table 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.011
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 29.011 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2575 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 12.4999 | 2.51 | 1.882997 / 40.76 | element 2 |
| 3 | 132.363 | 1.67 | air |  |
| 4 | infinity | 3.42 | air | stop |
| 5 | -12.6926 | 1.3 | 1.568645 / 58.62 | element 3, asphere |
| 6 | 42.2729 | 1.24 | air | asphere |
| 7 | 39.5446 | 4.49 | 1.729157 / 54.68 | element 4 |
| 8 | -10.8939 | 3.5 | air |  |
| 9 | -8.0453 | 0.9 | 1.688931 / 31.07 | element 5 |
| 10 | -46.7537 | 1.8 | air |  |
| 11 | 53.3616 | 4.2 | 1.834807 / 42.71 | element 6 |
| 12 | -51.1095 | 1.67 | air |  |
| 13 | infinity | 2.8 | 1.55 / 55 |  |
| 14 | infinity | 7.801306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -3.31420091E-05 | 6.3280078E-04 | -7.94791014E-04 | 5.16490736E-04 | -1.85256318E-04 | 3.42570943E-05 | -2.85113391E-06 |
| 6 | 0 | 2.52530968E-05 | 3.93468129E-04 | -3.36277844E-04 | 1.41716341E-04 | -2.6795542E-05 | -5.25408104E-07 | 8.03629915E-07 |

| surface | A10 |
|---|---|
| 5 | 5.71858508E-08 |
| 6 | -7.33388738E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.011 | mm | 0.116 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
