# Zoom lens, 11 elements, 4.55 to 87.83 mm, f/3.81 to 6.95

- lens: US9088724B2/example-5
- source: US9088724B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 87.83
- f_number: 3.81 to 6.95
- half_field_deg: 40.56 to 2.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 9 aspheric surfaces. The focal length is 4.55 to 87.83 mm at f/3.81 to
6.95, with a half field of 40.56 to 2.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.81 | 40.56 | 0.12 | 21.62 | 3.09 | 1.5 | 2.81 |
| 2 | 20 | 6.4 | 10.475 | 9.03 | 7.73 | 4.8 | 7.68 | 2.23 |
| 3 | 87.83 | 6.95 | 2.47 | 19.88 | 0.14 | 3.31 | 10.83 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.404 | 0.8 | 1.8081 / 22.76 | element 1 |
| 2 | 14.066 | 0.1 | air |  |
| 3 | 12.768 | 3.71 | 1.43875 / 94.93 | element 2, asphere |
| 4 | -94.494 | d4 | air | asphere |
| 5 | -1187.563 | 0.4 | 2.001 / 29.13 | element 3 |
| 6 | 6.542 | 3 | air |  |
| 7 | 92.576 | 1.8 | 2.103 / 18.05 | element 4, asphere |
| 8 | -15.441 | 0.19 | air | asphere |
| 9 | -10.497 | 0.4 | 1.72903 / 54.04 | element 5, asphere |
| 10 | 66.198 | d10 | air | asphere |
| 11 | infinity | 0.66 | air | stop |
| 12 | 5.393 | 1.53 | 1.61881 / 63.85 | element 6, asphere |
| 13 | -26.412 | 0.83 | air | asphere |
| 14 | 16.838 | 1 | 1.58267 / 46.42 | element 7 |
| 15 | -81.02 | 0.4 | 1.91082 / 35.25 | element 8 |
| 16 | 3.923 | 0.12 | air |  |
| 17 | 4.201 | 1.79 | 1.51633 / 64.14 | element 9 |
| 18 | -9.498 | d18 | air |  |
| 19 | -17.541 | 0.4 | 1.72916 / 54.68 | element 10 |
| 20 | 6.839 | d20 | air |  |
| 21 | -870.491 | 1.98 | 1.7432 / 49.29 | element 11 |
| 22 | -8.469 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.05 | -2.18258E-05 | -2.42987E-08 | 0 |
| 4 | 0 | 1.68062E-06 | 9.96269E-08 | 0 |
| 7 | 0 | -2.142E-04 | -1.33123E-05 | 0 |
| 8 | 0 | -4.55648E-04 | -5.03409E-06 | 0 |
| 9 | -0.346 | 2.65954E-04 | -1.38245E-05 | 0 |
| 10 | 0 | 3.63978E-04 | -2.40843E-05 | 0 |
| 12 | 0.032 | -3.72331E-04 | -1.62761E-05 | 5.32199E-07 |
| 13 | 0 | 6.57111E-04 | -2.04252E-05 | 9.69213E-07 |
| 22 | 0.146 | 5.00654E-04 | -1.675E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.56 deg, position 1 | 3.39 | mm | 0.0678 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 87.83 | mm | 0.351 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
