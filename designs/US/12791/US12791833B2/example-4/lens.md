# Camera lens, 10 elements, 6.29 mm, f/5.59

- lens: US12791833B2/example-4
- source: US12791833B2
- example: Example 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 5.59
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 2 aspheric surfaces. The focal length is 6.29 mm at f/5.59, with a half field of
36.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.3435 | 1.0002 | 1.7645 / 49.1 | element 1, asphere |
| 2 | 2.4686 | 1.6171 | air | asphere |
| 3 | -64.0782 | 1.0098 | 1.43875 / 94.66 | element 2 |
| 4 | 6.6035 | 2.8977 | 2.001 / 29.14 | element 3 |
| 5 | -22.3682 | 0.0998 | air |  |
| 6 | 9.4359 | 0.9998 | 1.80518 / 25.42 | element 4 |
| 7 | 4.4564 | 0.1432 | air |  |
| 8 | 9.7304 | 1.4911 | 2.001 / 29.14 | element 5 |
| 9 | infinity | 0.0998 | air |  |
| 10 | infinity | 0.0998 | air | stop |
| 11 | 32.0987 | 2.1011 | 1.72916 / 54.68 | element 6 |
| 12 | -5.4526 | 0.1001 | air |  |
| 13 | -28.2581 | 0.7498 | 1.95906 / 17.47 | element 7 |
| 14 | 7.5389 | 1.2589 | air |  |
| 15 | -20.5644 | 3.3273 | 1.72916 / 54.68 | element 8 |
| 16 | -4.5441 | 0.7498 | 1.89286 / 20.36 | element 9 |
| 17 | -7.8724 | 0.1 | air |  |
| 18 | 13.2951 | 2.4843 | 1.95906 / 17.47 | element 10 |
| 19 | -297.9213 | 1 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.14 |  |
| 21 | infinity | 3.3983 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.7711167E-17 | -1.3252968E-03 | 2.9673563E-05 | -1.7033513E-05 | 2.1785158E-06 | 3.1389094E-07 | -9.0719392E-09 |
| 2 | -1 | -1.7195134E-16 | 2.4700645E-03 | -3.6667835E-04 | 9.740861E-05 | -1.3180785E-05 | -1.2208678E-06 | 6.4068048E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.2726979E-09 | 2.7146075E-11 | 9.101458E-12 | -5.285907E-14 | -2.1669838E-14 | 6.0389928E-17 | 3.0536131E-17 |
| 2 | 7.5889999E-09 | -2.2482109E-10 | -2.7815817E-11 | 5.1151435E-13 | 6.2565538E-14 | -7.0293404E-16 | -8.4868993E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -3.5507619E-20 | -2.3532564E-20 | 7.6349263E-24 | 7.6457313E-24 |
| 2 | 5.2368515E-19 | 6.3759239E-20 | -1.6098434E-22 | -2.0387059E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.06 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
