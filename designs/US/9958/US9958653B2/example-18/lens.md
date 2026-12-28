# Camera lens, 13 elements, 14.43 mm, f/1.29

- lens: US9958653B2/example-18
- source: US9958653B2
- example: Example 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.29
- half_field_deg: 41.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 6 aspheric surfaces. The focal length is 14.43 mm at
f/1.29, with a half field of 41.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.405 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.929 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 17.901 | 4 | air |  |
| 3 | 24.421 | 1.5 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.462 | 5.17 | air | asphere |
| 5 | 52.566 | 1.5 | 1.437 / 95 | element 3 |
| 6 | 28.072 | 5.41 | 2.001 / 29.14 | element 4 |
| 7 | -71.603 | 1 | 1.51633 / 64.14 | element 5 |
| 8 | 15.139 | 7.33 | air |  |
| 9 | -18.586 | 1.2 | 1.85478 / 24.8 | element 6 |
| 10 | 21.871 | 5.95 | 1.72916 / 54.68 | element 7 |
| 11 | -29.638 | 1.4 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 94.121 | 5.54 | 2.001 / 29.14 | element 8 |
| 14 | -29.643 | 0.4 | air |  |
| 15 | 27.732 | 7.76 | 1.497 / 81.61 | element 9 |
| 16 | -24.212 | 1.2 | 2.001 / 29.14 | element 10 |
| 17 | -99.919 | 2.1 | air |  |
| 18 | 65.587 | 1.2 | 1.88202 / 37.22 | element 11, asphere |
| 19 | 24.192 | 7.58 | air | asphere |
| 20 | 32.429 | 7.04 | 1.59201 / 67.02 | element 12, asphere |
| 21 | -18.988 | 2.1 | air | asphere |
| 22 | -70.072 | 1.5 | 1.85478 / 24.8 | element 13 |
| 23 | -618.266 | 11.44 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.85778E-05 | -2.66707E-07 | 5.45926E-10 |
| 4 | 0 | 1.59076E-05 | -3.30881E-07 | -4.15775E-11 |
| 18 | 0 | 2.16423E-05 | -8.58061E-09 | -1.86603E-11 |
| 19 | 0 | 2.63675E-05 | 2.34271E-08 | -1.58562E-10 |
| 20 | 0 | -8.13151E-06 | 3.39928E-08 | -5.41088E-11 |
| 21 | 0 | 4.56091E-05 | -3.72661E-08 | 2.01968E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.405 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
