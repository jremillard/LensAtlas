# Zoom lens, 17 elements, 12.36 to 97.99 mm, f/4.08 to 4.07

- lens: US10061106B2/example-19
- source: US10061106B2
- example: Example 19, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 97.99
- f_number: 4.08 to 4.07
- half_field_deg: 41.5 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 97.99 mm at f/4.08
to 4.07, with a half field of 41.5 to 6.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.5 | 0.78 | 37.63 | 2.55 | 4.35 |
| 2 | 34.63 | 4.08 | 16.835 | 25 | 13.67 | 10.27 | 12.39 |
| 3 | 97.99 | 4.07 | 6.05 | 54.27 | 1.3 | 19.82 | 12.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.396 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.283 | 7.1 | 1.497 / 81.54 | element 2 |
| 3 | -13762.746 | 0.15 | air |  |
| 4 | 61.694 | 4.92 | 1.497 / 81.54 | element 3 |
| 5 | 169.527 | d5 | air |  |
| 6 | 255.318 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 14.243 | 7.5 | air | asphere |
| 8 | -21.189 | 1 | 1.59282 / 68.63 | element 5 |
| 9 | 35.053 | 4.47 | 2.05023 / 27 | element 6 |
| 10 | -36.266 | 1.1 | air |  |
| 11 | -21.767 | 1.2 | 1.83481 / 42.71 | element 7 |
| 12 | -56.277 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.219 | 4.51 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -660.457 | 4.17 | air | asphere |
| 16 | 65.382 | 3.44 | 1.497 / 81.54 | element 9 |
| 17 | -53.694 | 0.45 | air |  |
| 18 | 54.655 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.446 | 3.97 | 1.497 / 81.54 | element 11 |
| 20 | 69.236 | 1.2 | air |  |
| 21 | 25.201 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 18.092 | 4.84 | 1.58253 / 59.32 | element 13 |
| 23 | -70.149 | d23 | air | asphere |
| 24 | 213.86 | 0.9 | 1.83481 / 42.71 | element 14 |
| 25 | 11.484 | 3.1 | 1.8081 / 22.76 | element 15 |
| 26 | 18.898 | d26 | air |  |
| 27 | 30.229 | 1.2 | 2.001 / 29.13 | element 16 |
| 28 | 20.202 | 9.62 | 1.51593 / 64.25 | element 17 |
| 29 | -30.26 | 12.69 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.04869E-05 | 1.54782E-07 | -5.55781E-10 | 8.46666E-13 | 0 |
| 7 | 0 | -3.52903E-05 | 8.36972E-08 | -3.35235E-10 | 6.98324E-12 | -4.01323E-14 |
| 14 | 0 | -1.13226E-05 | -1.21642E-08 | -2.28856E-10 | 9.52724E-13 | 0 |
| 15 | 0 | 9.93458E-06 | -3.15931E-08 | -6.14539E-12 | 0 | 0 |
| 23 | 0 | 8.35105E-06 | -5.28477E-09 | 8.37223E-12 | 0 | 0 |
| 29 | 0 | 4.41962E-06 | -6.03687E-08 | 1.88526E-10 | -6.28225E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 97.99 | mm | 0.392 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
