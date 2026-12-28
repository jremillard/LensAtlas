# Wide-angle lens, 15 elements, 7.2 mm, f/2.88

- lens: US9958656B2/example-12
- source: US9958656B2
- example: Example 12, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: 2.88
- half_field_deg: 58.41
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 15 elements and 8 aspheric surfaces. The focal length is 7.2 mm at f/2.88, with a
half field of 58.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.857 | 2.7 | 1.883 / 40.8 | element 1 |
| 2 | 24.161 | 4.85 | air |  |
| 3 | 29.02 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | 19.322 | 2.97 | air |  |
| 5 | 22.072 | 2.5 | 1.8061 / 40.88 | element 3, asphere |
| 6 | 12.388 | 12.51 | air | asphere |
| 7 | -50.251 | 1.7 | 1.437 / 95.1 | element 4 |
| 8 | 33.573 | 0.42 | air |  |
| 9 | 30.981 | 4 | 1.90366 / 31.32 | element 5 |
| 10 | 90.155 | 28.04 | air |  |
| 11 | 16.598 | 4 | 1.8061 / 40.88 | element 6, asphere |
| 12 | 22.336 | 7.98 | air | asphere |
| 13 | infinity | 1.25 | air | stop |
| 14 | 41.481 | 0.7 | 1.51633 / 64.14 | element 7 |
| 15 | 31.481 | 2.58 | 1.497 / 81.61 | element 8 |
| 16 | -27.003 | 2.61 | air |  |
| 17 | -14.574 | 0.8 | 1.53996 / 59.46 | element 9 |
| 18 | 12.504 | 3.11 | 1.497 / 81.61 | element 10 |
| 19 | 1684.817 | 0.15 | air |  |
| 20 | 26.235 | 3.41 | 1.497 / 81.61 | element 11, asphere |
| 21 | -23.92 | 0.15 | air | asphere |
| 22 | -171.223 | 3 | 1.437 / 95.1 | element 12 |
| 23 | -17.233 | 1 | air |  |
| 24 | 33.531 | 2.09 | 1.56883 / 56.36 | element 13 |
| 25 | -172.91 | 0.8 | 1.90366 / 31.32 | element 14 |
| 26 | 16.111 | 1.81 | air |  |
| 27 | 21 | 4 | 1.51633 / 64.06 | element 15, asphere |
| 28 | -119.058 | 14.59 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 5.07542E-05 | -3.26124E-07 | 7.23527E-10 | -5.64831E-13 | 0 |
| 6 | -0.545 | 5.47849E-05 | -3.95024E-07 | -1.11242E-09 | 1.043E-11 | -2.1235E-14 |
| 11 | 0 | 2.79972E-05 | 1.18399E-07 | 2.94567E-09 | -8.36669E-12 | 0 |
| 12 | 0 | 6.23392E-05 | 3.91477E-07 | 4.86816E-09 | -1.84851E-11 | 0 |
| 20 | 0 | -3.06299E-05 | 2.92993E-07 | -2.5356E-09 | 3.6819E-11 | 0 |
| 21 | 0 | 4.70106E-05 | 1.86947E-07 | -1.29414E-09 | 3.34999E-11 | 0 |
| 27 | 0 | 5.0845E-06 | -9.63084E-08 | 4.37614E-10 | 0 | 0 |
| 28 | 0 | 2.32475E-05 | -2.19104E-07 | 1.79764E-09 | -1.41583E-11 | 5.5114E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.41 deg | 10.19 | mm | 0.204 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 10.4417): table and aspheres match the print; real chief ray
  gives 10.44 against printed IH 10.19.
