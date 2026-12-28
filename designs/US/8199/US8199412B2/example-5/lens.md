# Zoom lens, 11 elements, 5.13 to 24.36 mm, f/3.99 to 5.99

- lens: US8199412B2/example-5
- source: US8199412B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.13 to 24.36
- f_number: 3.99 to 5.99
- half_field_deg: 37.69 to 8.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.13 to 24.36 mm at
f/3.99 to 5.99, with a half field of 37.69 to 8.69 degrees. The table gives 5 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.99 | 37.685 | 1.05 | 8.27 | 9.37 | 2.51 | 2.86 |
| 2 | 7.16 | 4.63 | 28.21 | 2.85 | 6.46 | 7.76 | 4.14 | 2.84 |
| 3 | 10.82 | 5.31 | 18.59 | 5.34 | 3.99 | 6.19 | 5.34 | 3.2 |
| 4 | 17.13 | 4.78 | 12.05 | 7.33 | 1.98 | 3.75 | 7.86 | 3.12 |
| 5 | 24.36 | 5.99 | 8.685 | 8.37 | 0.95 | 0.95 | 10.16 | 3.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.344 | 2.53 | air |  |
| 3 | infinity | 8.17 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.89 | 2.73 | 1.693 / 53.14 | element 2, asphere |
| 6 | -12.358 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -14.03 | 0.7 | 1.74283 / 49.33 | element 3, asphere |
| 9 | 23.985 | 0.67 | air | asphere |
| 10 | -27.503 | 1.77 | 1.92286 / 20.88 | element 4 |
| 11 | -8.238 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 38553.003 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.817 | 3.07 | 1.4965 / 81.61 | element 6, asphere |
| 15 | -10.469 | 0.2 | air | asphere |
| 16 | 14 | 3.07 | 1.497 / 81.54 | element 7 |
| 17 | -14 | 0.5 | 1.58144 / 40.75 | element 8 |
| 18 | 150.454 | 0.59 | air |  |
| 19 | 30 | 0.5 | 1.90366 / 31.32 | element 9 |
| 20 | 4.092 | 1.98 | 1.48749 / 70.23 | element 10 |
| 21 | 5.494 | d21 | air |  |
| 22 | 14.051 | 2.14 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -38.693 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.64858E-06 | -1.83257E-06 | 1.0523E-07 | -3.19943E-09 |
| 6 | 0 | 1.54747E-04 | -2.12125E-06 | 1.11612E-07 | -3.0712E-09 |
| 8 | 0 | -2.93079E-04 | 1.70515E-05 | -4.32202E-07 | -1.9488E-09 |
| 9 | 0 | -5.5353E-04 | 2.96255E-05 | -1.02726E-06 | -1.82092E-09 |
| 14 | 0 | -6.018E-04 | 2.02955E-06 | -3.78318E-07 | -5.72163E-10 |
| 15 | 0 | 3.62117E-04 | 1.47008E-06 | -2.56178E-07 | 0 |
| 22 | 0 | 3.32803E-04 | -2.78018E-06 | -1.08216E-06 | 3.36353E-09 |
| 23 | 0 | 4.97492E-04 | -1.65694E-05 | -9.73472E-07 | 5.71606E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.685 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 7.16 | mm | 0.0286 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 10.82 | mm | 0.0433 | printed | TABLE-US-00005 or the text next to it |
| f_4 | focal length | position 4 | 17.13 | mm | 0.0685 | printed | TABLE-US-00005 or the text next to it |
| f_5 | focal length | position 5 | 24.36 | mm | 0.0974 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.46138): the printed height may be that of the image
  sensor, or a rounded field angle.
