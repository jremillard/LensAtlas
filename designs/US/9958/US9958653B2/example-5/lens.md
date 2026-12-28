# Camera lens, 13 elements, 14.43 mm, f/1.25

- lens: US9958653B2/example-5
- source: US9958653B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.43
- f_number: 1.25
- half_field_deg: 41.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.43 mm at
f/1.25, with a half field of 41.04 degrees.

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
- Half field: 41.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55 | 1.5 | 1.51633 / 64.14 | element 1 |
| 2 | 18.17 | 4 | air | asphere |
| 3 | 28.573 | 1.5 | 1.43875 / 94.93 | element 2 |
| 4 | 15.059 | 5.57 | air |  |
| 5 | 39.782 | 1.5 | 1.497 / 81.61 | element 3 |
| 6 | 21.771 | 6.21 | 2.001 / 29.13 | element 4 |
| 7 | -163.886 | 1 | 1.51633 / 64.14 | element 5 |
| 8 | 15.085 | 7.58 | air |  |
| 9 | -20.995 | 1.2 | 1.84666 / 23.78 | element 6 |
| 10 | 20.978 | 6.12 | 1.72916 / 54.68 | element 7 |
| 11 | -34.822 | 1.4 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 83.738 | 6.07 | 1.90366 / 31.32 | element 8 |
| 14 | -27.721 | 0.4 | air |  |
| 15 | 22.24 | 8.81 | 1.43875 / 94.93 | element 9 |
| 16 | -22.947 | 1.2 | 2.001 / 29.13 | element 10 |
| 17 | -60.576 | 2.1 | air |  |
| 18 | 108.64 | 1.2 | 1.7432 / 49.34 | element 11, asphere |
| 19 | 22.708 | 6.73 | air | asphere |
| 20 | 45.35 | 6.49 | 1.72903 / 54.04 | element 12, asphere |
| 21 | -18.174 | 0.4 | air | asphere |
| 22 | -32.398 | 1.5 | 1.80518 / 25.42 | element 13 |
| 23 | -99.166 | 11.33 | air |  |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.23121E-06 | 1.18132E-08 | -1.23403E-10 |
| 18 | 0 | 4.49362E-05 | -2.7014E-07 | 3.65234E-10 |
| 19 | 0 | 6.80175E-05 | -1.65974E-07 | -4.13549E-10 |
| 20 | 0 | -8.97352E-07 | 7.39063E-08 | -2.52588E-10 |
| 21 | 0 | 3.80931E-05 | -7.73568E-09 | 1.2869E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.43 | mm | 0.0577 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.04 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
