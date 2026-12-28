# Zoom lens, 11 elements, 4.55 to 131.12 mm, f/2.87 to 6.7

- lens: US9158099B2/example-1
- source: US9158099B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 131.12
- f_number: 2.87 to 6.7
- half_field_deg: 45.05 to 1.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.55 to 131.12 mm at f/2.87
to 6.7, with a half field of 45.05 to 1.69 degrees. The table gives 3 positions.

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
| 1 | 4.55 | 2.87 | 45.05 | 0.3 | 18.77 | 3.28 | 3.16 | 6.17 |
| 2 | 23.21 | 4.96 | 9.08 | 15.18 | 7.44 | 8.14 | 11.81 | 4.34 |
| 3 | 131.12 | 6.7 | 1.69 | 27.32 | 0.54 | 8.78 | 17.42 | 0.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.551 | 0.8 | 1.91082 / 35.25 | element 1 |
| 2 | 22.771 | 3.3 | 1.497 / 81.54 | element 2 |
| 3 | -313.298 | 0.1 | air |  |
| 4 | 20.122 | 2.42 | 1.497 / 81.54 | element 3 |
| 5 | 70.096 | d5 | air |  |
| 6 | 200 | 0.3 | 1.91082 / 35.25 | element 4 |
| 7 | 6.188 | 2.85 | air |  |
| 8 | -10.241 | 0.4 | 1.7432 / 49.34 | element 5, asphere |
| 9 | 18.541 | 0.1 | air | asphere |
| 10 | 13.845 | 1.55 | 1.94595 / 17.98 | element 6 |
| 11 | -54.863 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 7.931 | 2.14 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -20.215 | 1.83 | air | asphere |
| 15 | 439.84 | 0.4 | 1.91082 / 35.25 | element 8 |
| 16 | 6.873 | 2.15 | 1.497 / 81.54 | element 9 |
| 17 | -8.668 | d17 | air |  |
| 18 | -16.437 | 0.5 | 1.5311 / 55.91 | element 10 |
| 19 | 15.006 | d19 | air |  |
| 20 | 241.479 | 2.15 | 1.5311 / 55.91 | element 11, asphere |
| 21 | -8.401 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.07582E-04 | 7.40085E-07 | -2.43096E-07 | 0 |
| 9 | 0 | 3.13493E-04 | -6.29781E-06 | 0 | 0 |
| 13 | 0 | -1.86188E-04 | 1.33104E-06 | -6.54846E-08 | 1.60686E-09 |
| 14 | 0 | 4.2072E-04 | -4.71232E-07 | 0 | 0 |
| 20 | 0 | -4.57271E-04 | 0 | 0 | 0 |
| 21 | 0 | 2.57842E-05 | 2.01462E-06 | -3.08194E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 23.21 | mm | 0.0928 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 131.12 | mm | 0.524 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
