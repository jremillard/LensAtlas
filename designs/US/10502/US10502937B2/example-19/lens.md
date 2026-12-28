# Zoom lens, 12 elements, 3.95 to 58.01 mm, f/1.63 to 3.52

- lens: US10502937B2/example-19
- source: US10502937B2
- example: Example 19, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.95 to 58.01
- f_number: 1.63 to 3.52
- half_field_deg: 44.17 to 3.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 12 elements and 8 aspheric surfaces. The focal length is
3.95 to 58.01 mm at f/1.63 to 3.52, with a half field of 44.17 to 3.48 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.95 | 1.63 | 44.175 | 0.6 | 45.34 | 12.89 | 1.85 | 7.52 |
| 2 | 15.13 | 2.55 | 13.035 | 27.08 | 18.85 | 5.1 | 5.45 | 11.71 |
| 3 | 58.01 | 3.52 | 3.475 | 44.67 | 1.27 | 1.2 | 13.51 | 7.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.214 | 1.6 | 2.001 / 29.13 | element 1 |
| 2 | 41.631 | 9.7 | 1.58313 / 59.38 | element 2 |
| 3 | 311.597 | 0.25 | air |  |
| 4 | 44.015 | 6.2 | 1.72916 / 54.68 | element 3 |
| 5 | 175.043 | d5 | air |  |
| 6 | 180.669 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 10.084 | 6.65 | air |  |
| 8 | -22.237 | 0.8 | 1.861 / 37.1 | element 5, asphere |
| 9 | 15.411 | 2.19 | air | asphere |
| 10 | 59.435 | 1 | 1.8515 / 40.78 | element 6 |
| 11 | 17.312 | 5.55 | 2.001 / 29.13 | element 7 |
| 12 | -33.745 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 15.942 | 4.4 | 1.7432 / 49.34 | element 8, asphere |
| 15 | -57.763 | 4.5 | air | asphere |
| 16 | 39.599 | 1 | 1.85478 / 24.8 | element 9 |
| 17 | 8.583 | 4.5 | 1.497 / 81.54 | element 10 |
| 18 | -37.64 | d18 | air |  |
| 19 | -35.253 | 1 | 1.53071 / 55.69 | element 11, asphere |
| 20 | 16.567 | d20 | air | asphere |
| 21 | 10.542 | 4.98 | 1.53071 / 55.69 | element 12, asphere |
| 22 | -18.462 | 1.9 | air | asphere |
| 23 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.1 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.639E-05 | -6.59696E-07 | 1.82009E-09 |
| 9 | 0 | -6.09643E-05 | -5.94685E-07 | 2.45748E-09 |
| 14 | 0 | -1.95196E-05 | 0 | 0 |
| 15 | 0 | 3.07519E-05 | 0 | 0 |
| 19 | 0 | 5.7095E-05 | 0 | 0 |
| 20 | 0 | 5.6037E-05 | 0 | 0 |
| 21 | 0 | 4.09049E-05 | 1.0863E-06 | 0 |
| 22 | 0 | 4.67965E-04 | -2.27356E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.95 | mm | 0.0158 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.175 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 15.13 | mm | 0.0605 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 58.01 | mm | 0.232 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
