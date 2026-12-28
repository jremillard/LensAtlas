# Zoom lens, 9 elements, 3.49 to 9.94 mm, f/2.44 to 4.71

- lens: US9291799B2/example-8
- source: US9291799B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.49 to 9.94
- f_number: 2.44 to 4.71
- half_field_deg: 34.36 to 12.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 12 aspheric surfaces. The focal
length is 3.49 to 9.94 mm at f/2.44 to 4.71, with a half field of 34.36 to 12.66 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.49 | 2.44 | 34.36 | 7.32 | 2.01 | 1.1 |
| 2 | 5.82 | 3.45 | 21.33 | 4.26 | 0.9 | 5.28 |
| 3 | 9.94 | 4.71 | 12.66 | 0.75 | 2.1 | 7.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200 | 0.4 | 1.7432 / 49.29 | element 1, asphere |
| 2 | 3.692 | 1.2 | air | asphere |
| 3 | infinity | 4.7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.35 | air |  |
| 5 | 8.924 | 0.65 | 1.94595 / 17.98 | element 2 |
| 6 | 12.689 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.059 | 1.47 | 1.4971 / 81.56 | element 3, asphere |
| 9 | -28.249 | 0.5 | air | asphere |
| 10 | 3.991 | 1.19 | 1.497 / 81.54 | element 4 |
| 11 | 7.566 | 0.4 | 2.001 / 29.13 | element 5 |
| 12 | 3 | 0.37 | air |  |
| 13 | 5.917 | 1.15 | 1.53367 / 55.82 | element 6, asphere |
| 14 | -10.389 | d14 | air | asphere |
| 15 | -10.841 | 0.76 | 1.53367 / 55.82 | element 7, asphere |
| 16 | -3.448 | 0.31 | air | asphere |
| 17 | -2.956 | 0.4 | 1.53367 / 55.82 | element 8, asphere |
| 18 | 33.329 | d18 | air | asphere |
| 19 | 8.884 | 0.9 | 1.53367 / 55.82 | element 9, asphere |
| 20 | -21.805 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.22684E-04 | -2.52912E-05 | 0 | 0 |
| 2 | -0.485 | 1.90053E-04 | 7.4267E-05 | -7.20348E-06 | 0 |
| 8 | -3.162 | 4.0446E-03 | -2.22388E-04 | 7.89689E-06 | 3.8689E-07 |
| 9 | 3.735 | -1.28763E-04 | 7.27635E-05 | -1.62107E-05 | 1.77773E-06 |
| 13 | 0 | -8.54796E-04 | 4.44393E-04 | 0 | 0 |
| 14 | -5 | 2.27778E-04 | 3.99119E-04 | 0 | 0 |
| 15 | 0 | 2.21189E-03 | 3.4419E-04 | 0 | 0 |
| 16 | 0 | 6.13826E-03 | 8.04562E-04 | 0 | 0 |
| 17 | 0 | 7.6097E-03 | 1.11618E-03 | 0 | 0 |
| 18 | 0 | 1.64654E-03 | 1.97227E-04 | 1.54732E-05 | 0 |
| 19 | 0 | -1.04944E-05 | -1E-04 | 1.85791E-05 | 0 |
| 20 | 0 | 5E-04 | 1E-04 | 9.70322E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.49 | mm | 0.014 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 5.82 | mm | 0.0233 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 9.94 | mm | 0.0398 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
