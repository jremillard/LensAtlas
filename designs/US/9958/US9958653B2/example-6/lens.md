# Camera lens, 12 elements, 14.28 mm, f/1.41

- lens: US9958653B2/example-6
- source: US9958653B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.28
- f_number: 1.41
- half_field_deg: 41.76
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 14.28 mm at
f/1.41, with a half field of 41.76 degrees.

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
- Half field: 41.755 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.5 | 1.59522 / 67.74 | element 1 |
| 2 | 12.478 | 5.84 | air |  |
| 3 | 40 | 1 | 1.497 / 81.61 | element 2, asphere |
| 4 | 14.998 | 3.16 | air | asphere |
| 5 | 35.972 | 3.92 | 2.001 / 29.13 | element 3 |
| 6 | -42.32 | 1 | 1.43875 / 94.93 | element 4 |
| 7 | 414.837 | 4.27 | air |  |
| 8 | -27.03 | 1.2 | 1.80518 / 25.42 | element 5 |
| 9 | 18.406 | 5.66 | 1.497 / 81.61 | element 6 |
| 10 | -30.278 | 1.4 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 68.685 | 4.59 | 2.001 / 29.13 | element 7 |
| 13 | -26.82 | 0.4 | air |  |
| 14 | 36.721 | 5.71 | 1.59522 / 67.74 | element 8 |
| 15 | -19.927 | 1.2 | 1.84666 / 23.78 | element 9 |
| 16 | 694.79 | 2.8 | air |  |
| 17 | 75.396 | 1.2 | 1.72903 / 54.04 | element 10, asphere |
| 18 | 17.574 | 5.84 | air | asphere |
| 19 | 41.636 | 6 | 1.72903 / 54.04 | element 11, asphere |
| 20 | -16.928 | 0.4 | air | asphere |
| 21 | -32.103 | 1.4 | 1.84666 / 23.78 | element 12 |
| 22 | -107.619 | 11.35 | air |  |
| 23 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.55995E-05 | -8.99603E-08 | 0 |
| 4 | 0 | -5.23687E-05 | -2.97602E-07 | -1.85881E-10 |
| 17 | 0 | -4.88103E-06 | -1.26125E-07 | 5.63953E-10 |
| 18 | 0 | 1.93156E-05 | -1.60732E-07 | 0 |
| 19 | 0 | 1.68798E-05 | 1.8607E-08 | 2.04658E-11 |
| 20 | 0 | 5.56507E-05 | -3.84768E-08 | 5.5656E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.28 | mm | 0.0571 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.755 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
