# Zoom lens, 11 elements, 4.79 to 23 mm, f/1.85 to 2.83

- lens: US8804249B2/example-1
- source: US8804249B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.79 to 23
- f_number: 1.85 to 2.83
- half_field_deg: 39.12 to 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.79 to 23 mm at f/1.85 to
2.83, with a half field of 39.12 to 9.38 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79 | 1.85 | 39.125 | 0.3 | 19.38 | 3.4 | 5.03 |
| 2 | 10 | 2.22 | 21.355 | 5.14 | 7.81 | 4.69 | 7.48 |
| 3 | 23 | 2.83 | 9.375 | 12.79 | 1.8 | 9.73 | 8.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.767 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 18.379 | 0.01 | 1.56384 / 60.67 | element 2 |
| 3 | 18.379 | 2.79 | 1.804 / 46.58 | element 3 |
| 4 | 162.345 | d4 | air |  |
| 5 | 86.97 | 0.4 | 1.91082 / 35.25 | element 4 |
| 6 | 6.745 | 3.73 | air |  |
| 7 | -27.629 | 0.4 | 1.8061 / 40.88 | element 5, asphere |
| 8 | 23.484 | 0.49 | air | asphere |
| 9 | 19.296 | 1.8 | 1.94595 / 17.98 | element 6 |
| 10 | -82.786 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 8.464 | 2.06 | 1.7432 / 49.29 | element 7, asphere |
| 13 | 366.703 | 0.89 | air | asphere |
| 14 | 10.086 | 1.84 | 1.7432 / 49.34 | element 8 |
| 15 | 103.649 | 0.4 | 1.8081 / 22.76 | element 9 |
| 16 | 5.864 | 1.02 | air |  |
| 17 | 40.235 | 1.09 | 1.497 / 81.54 | element 10 |
| 18 | -23.177 | d18 | air | asphere |
| 19 | 10.855 | 1.45 | 1.53071 / 55.69 | element 11, asphere |
| 20 | 47.619 | d20 | air |  |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.4 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -5.35819E-05 | 1.60135E-06 | -3.41455E-08 | 0 | 0 |
| 8 | 0 | -1.10676E-04 | 1.2824E-06 | -5.21188E-08 | 0 | 0 |
| 12 | 0 | -1.02456E-04 | -2.69926E-06 | 1.12185E-07 | -5E-09 | -1E-10 |
| 13 | 0 | 1.05785E-04 | -1.68222E-06 | 9.33808E-08 | -8.24415E-09 | 0 |
| 18 | 0 | -2.39779E-05 | -1.15333E-06 | 4.59298E-07 | 0 | 0 |
| 19 | 0 | -1.18432E-04 | 2.82205E-07 | 9.00876E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23 | mm | 0.092 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
