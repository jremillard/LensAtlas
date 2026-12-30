# Zoom lens, 24 elements, 10 mm, f/1.75

- lens: US7583449B2/example-5
- source: US7583449B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.75
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 24 elements and 2 aspheric surfaces. The focal length is 10 mm at f/1.75, with a
half field of 28.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 367.172 | 5.5 | 1.717362 / 29.5 | element 1 |
| 2 | 177.622 | 0.2 | air |  |
| 3 | 177.027 | 20.66 | 1.43387 / 95.1 | element 2 |
| 4 | -789.822 | 0.3 | air |  |
| 5 | 175.986 | 19.46 | 1.43387 / 95.1 | element 3 |
| 6 | -17084.408 | 0.3 | air |  |
| 7 | 140.587 | 13.26 | 1.496999 / 81.5 | element 4 |
| 8 | 320.763 | 3.42 | air |  |
| 9 | -400.153 | 2 | 1.882997 / 40.8 | element 5 |
| 10 | 49.572 | 7.5 | air |  |
| 11 | -175.956 | 1.8 | 1.754998 / 52.3 | element 6 |
| 12 | 66.685 | 5.47 | air |  |
| 13 | -69.295 | 1.8 | 1.772499 / 49.6 | element 7 |
| 14 | 47.661 | 7.7 | 1.922864 / 21.3 | element 8 |
| 15 | -224.348 | 177.13 | air |  |
| 16 | 774.231 | 6.12 | 1.701536 / 41.2 | element 9 |
| 17 | -106.451 | 0.3 | air | asphere |
| 18 | 96.006 | 2.5 | 1.784723 / 25.7 | element 10 |
| 19 | 50.918 | 13.86 | 1.670029 / 47.2 | element 11 |
| 20 | -262.819 | 0.2 | air |  |
| 21 | 313.147 | 14.98 | 1.60342 / 38 | element 12, asphere |
| 22 | -54.602 | 2.5 | 1.84666 / 23.8 | element 13 |
| 23 | 523.068 | 0.2 | air |  |
| 24 | 206.353 | 9.62 | 1.701536 / 41.2 | element 14 |
| 25 | -114.998 | 7 | air |  |
| 26 | infinity | 1.44 | air | stop |
| 27 | -43.145 | 1.8 | 1.785896 / 44.2 | element 15 |
| 28 | 20.613 | 4.37 | 1.805181 / 25.4 | element 16 |
| 29 | 57.648 | 6.58 | air |  |
| 30 | -27.058 | 1.6 | 1.729157 / 54.7 | element 17 |
| 31 | 31.702 | 12.34 | 1.60342 / 38 | element 18 |
| 32 | -27.06 | 25.36 | air |  |
| 33 | -480.705 | 7.6 | 1.51633 / 38 | element 19 |
| 34 | -36.58 | 0.2 | air |  |
| 35 | -350.545 | 1.98 | 1.804 / 46.6 | element 20 |
| 36 | 35.497 | 9 | 1.51633 / 64.1 | element 21 |
| 37 | -52.453 | 1.1 | air |  |
| 38 | -139.614 | 7.29 | 1.548141 / 45.8 | element 22 |
| 39 | -32.513 | 2.2 | 1.805181 / 25.4 | element 23 |
| 40 | -108.641 | 0.2 | air |  |
| 41 | 41.444 | 6.48 | 1.517417 / 52.4 | element 24 |
| 42 | -402.002 | 5 | air |  |
| 43 | infinity | 50 | 1.51633 / 64.1 |  |
| 44 | infinity | 13.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -1.628406E-04 | 5.05886E-08 | 4.200354E-12 | -4.343274E-17 |
| 21 | 0 | 0 | 3.424814E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 15, 25 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
