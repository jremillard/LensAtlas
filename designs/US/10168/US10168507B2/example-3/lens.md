# Camera lens, 9 elements, 45.14 mm, f/2.28

- lens: US10168507B2/example-3
- source: US10168507B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45.14
- f_number: 2.28
- half_field_deg: 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 45.14 mm at f/2.28, with a half field of 17.1
degrees.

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
- Half field: 17.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.462 | 4 | 1.62588 / 35.7 | element 1 |
| 2 | -182.661 | 1 | air |  |
| 3 | 23.063 | 3.75 | 1.6727 / 32.1 | element 2 |
| 4 | 28.918 | 1.5 | air |  |
| 5 | -322749549.102 | 1.05 | 1.80518 / 25.4 | element 3 |
| 6 | 21.852 | 3.74 | air |  |
| 7 | infinity | 2.62 | air | stop |
| 8 | infinity | 4 | 1.4971 / 81.6 | element 4, asphere |
| 9 | -29.291 | 1.31 | air | asphere |
| 10 | -19.5 | 2.01 | 1.71736 / 29.5 | element 5 |
| 11 | 19.5 | 6.3 | 1.883 / 40.8 | element 6 |
| 12 | -17.738 | 1.8 | air |  |
| 13 | 849.782 | 0.9 | 1.51633 / 64.1 | element 7 |
| 14 | 32.847 | 8.65 | air |  |
| 15 | -1045.527 | 1.5 | 1.651 / 56.2 | element 8 |
| 16 | 16.688 | 5.82 | 1.57099 / 50.8 | element 9 |
| 17 | -56.915 | 19.14 | air |  |
| 18 | infinity | 2.85 | 1.51742 / 52.4 |  |
| 19 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 6.7169851E-06 | -5.4995424E-06 | 2.8902055E-06 | -6.8309457E-07 | 3.302215E-08 | 1.1315671E-08 | 6.4881298E-11 |
| 9 | 0 | 1.1952991E-04 | -1.9260512E-05 | 7.5697161E-06 | -1.2354884E-06 | 5.2050562E-08 | 1.3059173E-08 | 2.7059486E-11 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 8 | -1.3845747E-10 | -2.2009918E-11 | -3.659909E-13 | 1.9083384E-13 | 4.258636E-14 | 3.7104275E-15 | -9.1966616E-17 |
| 9 | -1.5258249E-10 | -2.5270746E-11 | 9.810509E-13 | 2.4844166E-13 | 3.9731292E-14 | -1.2082214E-15 | -7.5385738E-17 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 8 | -7.5111858E-17 | -1.4373315E-17 | 1.6329594E-18 |
| 9 | -6.5674508E-17 | -2.7153187E-18 | 7.1031904E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45.14 | mm | 0.181 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
