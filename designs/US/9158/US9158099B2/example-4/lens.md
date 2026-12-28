# Zoom lens, 11 elements, 4.62 to 132.2 mm, f/3.36 to 7.44

- lens: US9158099B2/example-4
- source: US9158099B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.62 to 132.2
- f_number: 3.36 to 7.44
- half_field_deg: 44.95 to 1.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.62 to 132.2 mm at f/3.36 to
7.44, with a half field of 44.95 to 1.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.62 | 3.36 | 44.95 | 0.31 | 20.93 | 2.07 | 5.64 | 5.71 |
| 2 | 23.76 | 5.49 | 9.9 | 13.29 | 7.05 | 6.88 | 11.22 | 4.25 |
| 3 | 132.2 | 7.44 | 1.68 | 24.64 | 0.54 | 6.31 | 18.63 | 0.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.993 | 0.7 | 1.91082 / 35.25 | element 1 |
| 2 | 20.432 | 2.55 | 1.497 / 81.54 | element 2 |
| 3 | -1195.431 | 0.15 | air |  |
| 4 | 19.471 | 2.1 | 1.497 / 81.54 | element 3 |
| 5 | 96.944 | d5 | air |  |
| 6 | 51750.697 | 0.32 | 1.91082 / 35.25 | element 4 |
| 7 | 6.034 | 2.7 | air |  |
| 8 | -10.572 | 0.4 | 1.74156 / 49.21 | element 5, asphere |
| 9 | 18.207 | 0.1 | air | asphere |
| 10 | 14.599 | 1.45 | 1.94595 / 17.98 | element 6 |
| 11 | -42.442 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 6.123 | 1.87 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -17.594 | 1.25 | air | asphere |
| 15 | 281.206 | 0.4 | 1.91082 / 35.25 | element 8 |
| 16 | 4.5 | 2.1 | 1.58313 / 59.38 | element 9 |
| 17 | -12.416 | d17 | air |  |
| 18 | -30.599 | 0.4 | 1.5311 / 55.91 | element 10 |
| 19 | 8.315 | d19 | air |  |
| 20 | 5060.788 | 2.05 | 1.5311 / 55.91 | element 11, asphere |
| 21 | -8.85 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 6.95097E-05 | 2.13361E-06 | 0 |
| 9 | 0 | 1.32456E-06 | 2.1551E-06 | 0 |
| 13 | 0 | -3.46827E-04 | -2.72804E-06 | -5.85149E-09 |
| 14 | 0 | 4.71774E-04 | -4.72805E-06 | 1.84083E-07 |
| 20 | 0 | -2.64793E-04 | 0 | 0 |
| 21 | 0 | 1.05141E-04 | 1.89001E-07 | -6.95062E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.62 | mm | 0.0185 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 23.76 | mm | 0.095 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 132.2 | mm | 0.529 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
