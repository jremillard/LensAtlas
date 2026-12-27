# Camera lens, 9 elements, 11.4 mm, f/1.8

- lens: US12196926B2/example-3
- source: US12196926B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.4
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
on-board system, and moving apparatus". It has 9 elements and 6 aspheric surfaces. The focal length
is 11.4 mm at f/1.8.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.64 | 4.42 | 1.536 / 56 | element 1, asphere |
| 2 | 9 | 2.34 | air | asphere |
| 3 | 110.09 | 1.94 | 1.583 / 59.5 | element 2, asphere |
| 4 | 6.65 | 2.14 | air | asphere |
| 5 | 57 | 6.61 | 1.667 / 33.1 | element 3 |
| 6 | -15.42 | 1.7 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | 25.74 | 3.42 | 1.516 / 64.1 | element 4 |
| 9 | -8.37 | 2 | 1.805 / 25.4 | element 5 |
| 10 | -18.51 | 0.21 | air |  |
| 11 | 41.75 | 2.7 | 1.516 / 64.1 | element 6 |
| 12 | -51.97 | 0.2 | air |  |
| 13 | 13.76 | 5.4 | 1.595 / 67.7 | element 7 |
| 14 | -11.56 | 2.14 | 1.847 / 23.8 | element 8 |
| 15 | -20.16 | 1.01 | air | asphere |
| 16 | -83.33 | 2 | 1.536 / 56 | element 9, asphere |
| 17 | 12.86 | 1.04 | air |  |
| 18 | infinity | 1.08 | 1.517 / 64.2 |  |
| 19 | infinity | 0.96 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6 | 7.092E-04 | -2.794E-05 | 2.978E-07 | -1.132E-09 | 1.078E-12 |
| 2 | -1 | -4.096E-04 | -1.385E-05 | 3.33E-07 | -7.892E-09 | 1.7E-10 |
| 3 | 0 | 6.186E-04 | -4.435E-05 | 7.121E-07 | -3.561E-09 | -1.204E-11 |
| 4 | 0 | 1.102E-04 | -8.947E-05 | 2.42E-06 | -3.218E-08 | 1.477E-10 |
| 15 | 0 | -4.507E-04 | 5.794E-05 | -1.738E-06 | 1.783E-08 | 9.118E-11 |
| 16 | 0 | -5.74E-03 | 3.202E-04 | -8.27E-06 | 7.985E-08 | 4.866E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
