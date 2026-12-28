# Camera lens, 9 elements, 53.61 mm, f/1.88

- lens: US9491348B2/example-8
- source: US9491348B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 53.61
- f_number: 1.88
- half_field_deg: 21.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 4 aspheric surfaces. The focal length is 53.61 mm at f/1.88, with a half field of 21.84
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.052 | 2.07 | 1.64769 / 33.8 | element 1 |
| 2 | 79.562 | 9.46 | 1.8042 / 46.5 | element 2 |
| 3 | -48.817 | 0.3 | air |  |
| 4 | 31.166 | 1 | 1.69895 / 30.1 | element 3 |
| 5 | 17.577 | 7.84 | 1.755014 / 51.2 | element 4 |
| 6 | 127.515 | 1.58 | air | asphere |
| 7 | 20745.109 | 1 | 1.487489 / 70.4 | element 5 |
| 8 | 20.928 | 8.96 | air | asphere |
| 9 | infinity | 6.5 | air | stop |
| 10 | 49.988 | 7 | 1.851348 / 40.1 | element 6, asphere |
| 11 | -37.927 | 0.1 | air | asphere |
| 12 | -73.428 | 2 | 1.487489 / 70.4 | element 7 |
| 13 | 30.083 | 7 | air |  |
| 14 | -1014.562 | 7 | 1.603111 / 60.7 | element 8 |
| 15 | -17.5 | 1 | 1.805181 / 25.5 | element 9 |
| 16 | -99.357 | 18.7 | air |  |
| 17 | infinity | 2 | 1.516798 / 64.2 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.3606E-06 | -1.22877E-08 | 6.38834E-11 | -1.03769E-13 |
| 8 | 0 | -1.68318E-06 | 3.07543E-08 | -1.07867E-10 | 5.64967E-13 |
| 10 | 0 | -3.66636E-07 | 1.42927E-09 | -1.7287E-11 | 6.40392E-13 |
| 11 | 0 | 2.54891E-06 | -1.11423E-09 | -2.12944E-11 | 6.44435E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.61 | mm | 0.214 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
