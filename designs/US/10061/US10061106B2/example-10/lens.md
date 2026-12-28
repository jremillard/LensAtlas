# Zoom lens, 17 elements, 12.28 to 97.99 mm, f/4.07 to 4.09

- lens: US10061106B2/example-10
- source: US10061106B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.28 to 97.99
- f_number: 4.07 to 4.09
- half_field_deg: 41.72 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 17 elements and 6 aspheric surfaces. The focal length is 12.28 to 97.99 mm at f/4.07
to 4.09, with a half field of 41.72 to 6.05 degrees. The table gives 3 positions.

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
| 1 | 12.28 | 4.07 | 41.715 | 0.6 | 36.06 | 2.5 | 5.65 |
| 2 | 34.62 | 4.09 | 16.875 | 20.93 | 11.53 | 11.1 | 12.35 |
| 3 | 97.99 | 4.09 | 6.055 | 52.49 | 1.3 | 18.71 | 12.85 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.903 | 2.3 | 1.85478 / 24.8 | element 1 |
| 2 | 67.906 | 7.01 | 1.497 / 81.54 | element 2 |
| 3 | infinity | 0.15 | air |  |
| 4 | 59.377 | 5.29 | 1.497 / 81.54 | element 3 |
| 5 | 180.701 | d5 | air |  |
| 6 | 266.105 | 1.5 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 14.041 | 7.4 | air | asphere |
| 8 | -23.048 | 1.2 | 1.59282 / 68.62 | element 5 |
| 9 | 29.447 | 4.2 | 2.00069 / 25.46 | element 6 |
| 10 | -47.325 | 1.31 | air |  |
| 11 | -21.94 | 1.3 | 1.83481 / 42.73 | element 7 |
| 12 | -50.649 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 22.959 | 3.91 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 355.464 | 3.67 | air | asphere |
| 16 | 56.909 | 3.67 | 1.497 / 81.54 | element 9 |
| 17 | -46.024 | 0.5 | air |  |
| 18 | 50.779 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 15.223 | 3.88 | 1.497 / 81.54 | element 11 |
| 20 | 54.561 | 1.2 | air |  |
| 21 | 24.498 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 17.421 | 5.13 | 1.59201 / 67.02 | element 13 |
| 23 | -56.759 | d23 | air | asphere |
| 24 | 119.978 | 0.9 | 1.804 / 46.57 | element 14 |
| 25 | 10.171 | 3.48 | 1.80809 / 22.76 | element 15 |
| 26 | 16.076 | d26 | air |  |
| 27 | 30 | 1.3 | 2.001 / 29.13 | element 16 |
| 28 | 19.033 | 10.44 | 1.51633 / 64.14 | element 17 |
| 29 | -29.578 | 10.82 | air | asphere |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.11148E-06 | 3.99766E-08 | -1.70384E-10 | 3.05186E-13 |
| 7 | 0 | -1.44023E-05 | -1.63674E-08 | 4.86033E-10 | -2.82106E-12 |
| 14 | 0 | -9.56972E-06 | -3.09123E-08 | -3.27923E-10 | 0 |
| 15 | 0 | 1.51315E-05 | -3.70823E-08 | -3.59209E-10 | 0 |
| 23 | 0 | 8.87338E-06 | -1.90718E-10 | 0 | 0 |
| 29 | 0 | -3.51851E-06 | -2.18767E-08 | -1.07188E-10 | -1.48622E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.28 | mm | 0.0491 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 34.62 | mm | 0.138 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 97.99 | mm | 0.392 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
