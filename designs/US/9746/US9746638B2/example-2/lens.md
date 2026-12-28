# Camera lens, 14 elements, 1 mm, f/2.4

- lens: US9746638B2/example-2
- source: US9746638B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.4, with a half field of 13.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.61822 | 0.166 | 1.95375 / 32.32 | element 1 |
| 2 | 2.51407 | 0.02 | air |  |
| 3 | 2.157 | 0.052 | 1.497 / 81.54 | element 2 |
| 4 | 0.28283 | 0.241 | air |  |
| 5 | 4.40896 | 0.089 | 1.755 / 52.32 | element 3 |
| 6 | -0.32888 | 0.033 | 1.89286 / 20.36 | element 4 |
| 7 | -1.02588 | 0.036 | air |  |
| 8 | -0.31467 | 0.041 | 1.8 / 29.84 | element 5 |
| 9 | 2.78021 | 0.073 | 1.6516 / 58.55 | element 6 |
| 10 | -0.47471 | 0.011 | air |  |
| 11 | -1.43329 | 0.047 | 1.95375 / 32.32 | element 7 |
| 12 | -0.46809 | 0.003 | air |  |
| 13 | 1.27109 | 0.033 | 1.95375 / 32.32 | element 8 |
| 14 | 9.80529 | 0.003 | air |  |
| 15 | infinity | 0.082 | air | stop |
| 16 | 5.07225 | 0.033 | 1.755 / 52.32 | element 9 |
| 17 | 0.4545 | 0.031 | air |  |
| 18 | -41.77007 | 0.033 | 1.51633 / 64.06 | element 10, asphere |
| 19 | 139.47539 | 0.465 | air | asphere |
| 20 | -38.15026 | 0.049 | 1.95375 / 32.32 | element 11 |
| 21 | -0.92788 | 0.003 | air |  |
| 22 | 0.86401 | 0.036 | 1.90366 / 31.31 | element 12 |
| 23 | 1.82375 | 0.013 | air |  |
| 24 | 5.22997 | 0.046 | 1.95375 / 32.32 | element 13 |
| 25 | -1.2536 | 0.003 | air |  |
| 26 | -1.52673 | 0.033 | 1.80518 / 25.42 | element 14 |
| 27 | 0.82695 | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 50330.526 | 7.5673513E+00 | 1.4506726E+01 | -1.5755261E+03 | 3.8046507E+04 |
| 19 | 76940.132 | 8.3136771E+00 | -1.8674367E+01 | 4.6999687E+01 | 8.9188892E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
