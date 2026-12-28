# Camera lens, 8 elements, 39.17 mm, f/3.6

- lens: US12817152B2/example-1
- source: US12817152B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.17
- f_number: 3.6
- half_field_deg: 34.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 39.17 mm at f/3.6, with a half field of 34.65
degrees.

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
- Half field: 34.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.19846 | 0.92 | 1.62004 / 36.26 | element 1 |
| 2 | 10.12038 | 3.769 | 1.64 / 60.2 | element 2 |
| 3 | 42.34013 | 4.981 | air |  |
| 4 | infinity | 3.95 | air | stop |
| 5 | -31.63718 | 1.27 | 1.60342 / 38.03 | element 3 |
| 6 | 16.54695 | 5 | 1.83481 / 42.72 | element 4 |
| 7 | -29.6529 | 2.25 | air |  |
| 8 | -7.69859 | 2 | 1.68948 / 31.02 | element 5, asphere |
| 9 | -10.97381 | 2.685 | air | asphere |
| 10 | 141.15091 | 4.378 | 1.85108 / 40.12 | element 6, asphere |
| 11 | -380.08659 | 5.823 | air | asphere |
| 12 | -17.99242 | 1 | 1.58144 / 40.75 | element 7 |
| 13 | -36.33207 | 0.5 | air |  |
| 14 | 223.54762 | 3.066 | 1.8919 / 37.13 | element 8 |
| 15 | -511.14616 | 6.596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1 | 2.9084412E-04 | -1.4614908E-07 | -1.1609589E-08 | 1.5647083E-10 | 3.8152823E-13 | -3.0142992E-14 | 4.2796907E-17 |
| 9 | -1 | 2.1122555E-04 | 8.6631017E-08 | 5.3668048E-09 | -4.4995346E-12 | -4.2413584E-13 | -5.8661475E-17 | -2.8767272E-18 |
| 10 | -1 | -1.3745177E-04 | 3.0220088E-07 | 1.2384234E-10 | 8.9845524E-13 | -8.4865883E-16 | -4.6373786E-19 | -1.5360996E-20 |
| 11 | -1 | -9.4935854E-05 | 5.1361077E-08 | 3.4477643E-10 | -3.1737706E-12 | 4.0817434E-15 | 1.5864915E-17 | -1.5143324E-20 |

| surface | A18 | A20 |
|---|---|---|
| 8 | 2.1723092E-18 | -1.0625629E-20 |
| 9 | 2.0876373E-19 | -8.7754928E-22 |
| 10 | -4.0024922E-22 | 1.1583699E-24 |
| 11 | -4.6354302E-22 | 1.2491368E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.17 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.596 | mm | 0.0264 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
