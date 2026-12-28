# Camera lens, 11 elements, 29.109 mm, f/2.9

- lens: US12474551B2/example-1
- source: US12474551B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.109
- f_number: 2.9
- half_field_deg: 25.26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 6 aspheric surfaces. The focal length is 29.109 mm at f/2.9, with a half field of
25.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 259.44525 | 1 | 1.58254 / 59.44 | element 1, asphere |
| 2 | 11.42635 | 2.89 | air | asphere |
| 3 | 95.17947 | 1.13 | 1.51633 / 64.14 | element 2 |
| 4 | 18.50036 | 1 | air |  |
| 5 | 18.74098 | 3.75 | 1.80611 / 33.29 | element 3 |
| 6 | -72.28533 | 2 | air |  |
| 7 | infinity | 6.69 | air | stop |
| 8 | 79.8183 | 3.71 | 1.497 / 81.54 | element 4 |
| 9 | -18.45388 | 1.87 | air |  |
| 10 | -11.37137 | 1 | 1.77047 / 29.74 | element 5 |
| 11 | 29.9463 | 4.71 | 1.497 / 81.54 | element 6 |
| 12 | -17.25886 | 0.53 | air |  |
| 13 | 40.08092 | 5.01 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -16.06849 | 2.301 | air | asphere |
| 15 | 1355.62916 | 2 | 1.98613 / 16.48 | element 8 |
| 16 | -58.35203 | 0.5 | air |  |
| 17 | -80.63177 | 1.71 | 1.6727 / 32.17 | element 9 |
| 18 | -31.0144 | 0.85 | 1.883 / 39.22 | element 10 |
| 19 | 17.59974 | 13.21 | air |  |
| 20 | -362.90949 | 4.47 | 1.51633 / 64.06 | element 11, asphere |
| 21 | -29.00029 | 17.731 | air | asphere |
| 22 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 23 | infinity | 1.094 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4396948E-05 | 0 | -7.5963315E-07 | 0 | -2.2725354E-09 | 0 | 7.2019214E-10 |
| 2 | 0 | -4.0187236E-05 | 0 | -3.8178518E-07 | 0 | -5.4098636E-08 | 0 | 2.3495932E-09 |
| 13 | 0 | -1.7843847E-05 | 0 | -6.5995223E-08 | 0 | 1.8437096E-09 | 0 | -2.5347955E-11 |
| 14 | 0 | 3.8791719E-05 | 0 | -1.4891402E-07 | 0 | 3.5802063E-09 | 0 | -4.1769287E-11 |
| 20 | 0 | -2.2626567E-06 | -7.0952262E-07 | 1.4860493E-07 | -4.3810692E-09 | -5.4028261E-10 | 6.3776223E-12 | 1.4554305E-12 |
| 21 | 0 | -1.4960212E-05 | 5.0389048E-06 | -4.8304387E-07 | -8.0620131E-10 | 1.4080434E-09 | 7.9810471E-11 | 1.3654881E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.1291689E-11 | 0 | 2.8269476E-13 | 0 | -1.4725889E-15 | 0 |
| 2 | 0 | -4.916319E-11 | 0 | 4.9032401E-13 | 0 | -1.7126359E-15 | 0 |
| 13 | 0 | 1.5476592E-13 | 0 | 1.1527442E-16 | 0 | -4.4874977E-18 | 0 |
| 14 | 0 | 2.0464846E-13 | 0 | 6.0430443E-16 | 0 | -7.4079572E-18 | 0 |
| 20 | 3.5058198E-13 | 9.7555868E-15 | -1.7508595E-15 | -1.4774613E-17 | -1.5738626E-17 | -9.6280788E-19 | 4.3535877E-20 |
| 21 | -5.2410713E-13 | -3.7873139E-14 | -2.0502988E-15 | 5.2818284E-17 | 1.5352864E-17 | 1.3005284E-18 | 5.0895333E-20 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 |
| 14 | 0 | 0 | 0 |
| 20 | 1.1041635E-20 | 2.3670175E-21 | -2.0340105E-22 |
| 21 | -1.5766933E-21 | -2.8173143E-23 | -4.2744026E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.109 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 25.26 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
