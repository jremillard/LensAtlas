# Wide-angle lens, 14 elements, 12.22 mm, f/1.43

- lens: US9958653B2/example-4
- source: US9958653B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.22
- f_number: 1.43
- half_field_deg: 46.19
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Imaging optical system and optical
apparatus including the same". It has 14 elements and 6 aspheric surfaces. The focal length is 12.22
mm at f/1.43, with a half field of 46.19 degrees.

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
- Half field: 46.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.098 | 1.5 | 1.48749 / 70.23 | element 1 |
| 2 | 18.539 | 1.95 | air |  |
| 3 | 21.083 | 1.5 | 1.72916 / 54.68 | element 2 |
| 4 | 14.117 | 4.99 | air |  |
| 5 | 19.014 | 1.5 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 10.725 | 2.91 | air | asphere |
| 7 | 25.87 | 3.45 | 2.001 / 29.13 | element 4 |
| 8 | 77.203 | 0.53 | air |  |
| 9 | 41.845 | 4.43 | 2.001 / 29.13 | element 5 |
| 10 | -39.803 | 1 | 1.54814 / 45.79 | element 6 |
| 11 | 14.737 | 8.27 | air |  |
| 12 | -25.729 | 1.2 | 1.85478 / 24.8 | element 7 |
| 13 | 22.371 | 4.87 | 1.72 / 43.69 | element 8 |
| 14 | -30.252 | 0.84 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 50.721 | 4.61 | 1.91082 / 35.25 | element 9 |
| 17 | -27.243 | 0.4 | air |  |
| 18 | 62.166 | 5.01 | 1.497 / 81.61 | element 10 |
| 19 | -17.526 | 1.2 | 2.001 / 29.13 | element 11 |
| 20 | -39.549 | 2.4 | air |  |
| 21 | -637.328 | 1.2 | 1.7432 / 49.34 | element 12, asphere |
| 22 | 36.803 | 6.73 | air | asphere |
| 23 | 41.788 | 6.17 | 1.6935 / 53.21 | element 13, asphere |
| 24 | -16.602 | 0.4 | air | asphere |
| 25 | -35.183 | 2 | 1.84666 / 23.78 | element 14 |
| 26 | -230.322 | 11.35 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -6.79321E-05 | -8.02738E-08 | 0 |
| 6 | -0.56 | -7.4995E-05 | -3.46303E-07 | 2.25935E-10 |
| 21 | 0 | 6.91286E-05 | -2.58182E-07 | 9.71591E-10 |
| 22 | 0 | 8.5527E-05 | -1.70347E-07 | 9.97225E-10 |
| 23 | 0 | 2.63288E-06 | 7.98087E-08 | 7.17631E-12 |
| 24 | 0 | 7.02984E-05 | -4.69949E-08 | 5.44468E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.22 | mm | 0.0489 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.19 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
