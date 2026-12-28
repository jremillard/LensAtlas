# Camera lens, 12 elements, 17.53 mm, f/1.42

- lens: US9958653B2/example-8
- source: US9958653B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.53
- f_number: 1.42
- half_field_deg: 36.02
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 17.53 mm at
f/1.42, with a half field of 36.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.025 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.59522 / 67.74 | element 1 |
| 2 | 16.786 | 4.17 | air |  |
| 3 | 51.357 | 1 | 1.497 / 81.61 | element 2, asphere |
| 4 | 19.813 | 2.49 | air | asphere |
| 5 | 46.028 | 3.31 | 2.001 / 29.13 | element 3 |
| 6 | -55.727 | 1 | 1.43875 / 94.93 | element 4 |
| 7 | 39.491 | 6.62 | air |  |
| 8 | -25.698 | 1.2 | 1.80518 / 25.42 | element 5 |
| 9 | 27.71 | 5.68 | 1.497 / 81.61 | element 6 |
| 10 | -24.016 | 1.4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 108.354 | 4.48 | 2.001 / 29.13 | element 7 |
| 13 | -29.617 | 0.4 | air |  |
| 14 | 24.807 | 6 | 1.59522 / 67.74 | element 8 |
| 15 | -36.499 | 1.2 | 1.84666 / 23.78 | element 9 |
| 16 | 62.738 | 2.1 | air |  |
| 17 | 35.827 | 1.2 | 1.72903 / 54.04 | element 10, asphere |
| 18 | 16.512 | 5.5 | air | asphere |
| 19 | 52.67 | 4.64 | 1.72903 / 54.04 | element 11, asphere |
| 20 | -23.182 | 0.4 | air | asphere |
| 21 | 123.676 | 2.84 | 1.84666 / 23.78 | element 12 |
| 22 | 37.648 | 12.71 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.2602E-05 | -7.50663E-08 | 0 |
| 4 | 0 | -9.81172E-06 | -9.11363E-08 | 2.46376E-10 |
| 17 | 0 | -7.48122E-06 | -1.48889E-07 | 5.33611E-10 |
| 18 | 0 | 1.01588E-05 | -1.82412E-07 | 0 |
| 19 | 0 | 2.03136E-05 | 2.24409E-08 | 1.17085E-10 |
| 20 | 0 | 3.46499E-05 | -5.41179E-08 | 4.32985E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.53 | mm | 0.0701 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.025 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
