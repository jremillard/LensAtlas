# Zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.08 to 4.07

- lens: US10061106B2/example-12
- source: US10061106B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98.01
- f_number: 4.08 to 4.07
- half_field_deg: 41.3 to 6.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.36 to 98.01 mm at f/4.08
to 4.07, with a half field of 41.3 to 6.09 degrees. The table gives 3 positions.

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
| 1 | 12.36 | 4.08 | 41.305 | 0.62 | 35.39 | 2.56 | 4.71 |
| 2 | 34.63 | 4.08 | 16.98 | 21.29 | 11.67 | 11.06 | 12.59 |
| 3 | 98.01 | 4.07 | 6.09 | 52.51 | 1.3 | 18.35 | 12.86 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.435 | 2.3 | 1.85478 / 24.8 | element 1 |
| 2 | 67.476 | 7.36 | 1.497 / 81.54 | element 2 |
| 3 | -4070.905 | 0.15 | air |  |
| 4 | 58.563 | 5.22 | 1.497 / 81.54 | element 3 |
| 5 | 169.257 | d5 | air |  |
| 6 | 435.257 | 1.5 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 14.713 | 7.45 | air | asphere |
| 8 | -19.285 | 1.2 | 1.618 / 63.4 | element 5 |
| 9 | 38.636 | 4.64 | 2.00069 / 25.46 | element 6 |
| 10 | -35.1 | 1.62 | air |  |
| 11 | -18.834 | 1.3 | 1.883 / 40.76 | element 7 |
| 12 | -32.239 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 21.901 | 4.33 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -264.54 | 3.44 | air | asphere |
| 16 | 89.201 | 3.34 | 1.53775 / 74.7 | element 9 |
| 17 | -40.822 | 0.4 | air |  |
| 18 | 70.377 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.392 | 3.47 | 1.497 / 81.54 | element 11 |
| 20 | 40.91 | 1.2 | air |  |
| 21 | 23.876 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.038 | 5.25 | 1.58313 / 59.38 | element 13 |
| 23 | -52.928 | d23 | air | asphere |
| 24 | 174.914 | 0.9 | 1.83481 / 42.73 | element 14 |
| 25 | 11.062 | 3.34 | 1.80809 / 22.76 | element 15 |
| 26 | 18.825 | d26 | air |  |
| 27 | 30 | 1.3 | 2.001 / 29.13 | element 16 |
| 28 | 21.715 | 9.68 | 1.497 / 81.54 | element 17 |
| 29 | -32.034 | 12 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -2.09906E-06 | 1.693E-07 | -7.61489E-10 | 1.42413E-12 |
| 7 | 0 | -2.63401E-05 | 1.05588E-07 | 8.58335E-10 | -4.56534E-12 |
| 14 | 0 | -9.76379E-06 | 4.51506E-09 | -2.24038E-10 | 0 |
| 15 | 0 | 2.13406E-05 | -4.11329E-09 | -2.02182E-10 | 0 |
| 23 | 0 | 7.55568E-06 | 1.1069E-08 | 3.53798E-11 | 0 |
| 29 | 0 | 2.96901E-06 | -5.66675E-08 | 2.18503E-10 | -5.85823E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 98.01 | mm | 0.392 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
