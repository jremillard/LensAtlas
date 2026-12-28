# Zoom lens, 11 elements, 3.26 to 10.72 mm, f/1.85 to 3.35

- lens: US10247928B2/example-1
- source: US10247928B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 3.26 to 10.72
- f_number: 1.85 to 3.35
- half_field_deg: 46.42 to 15.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus including
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 3.26 to 10.72 mm at
f/1.85 to 3.35, with a half field of 46.42 to 15.54 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 3.26 | 1.85 | 46.42 | 0.7 | 25.72 | 2.8 | 2.13 |
| 2 | 7.17 | 2.61 | 22.99 | 11.03 | 9.21 | 5.01 | 6.09 |
| 3 | 15.96 | 4.44 | 10.47 | 4.66 | 2.1 | 7.23 | 17.36 |
| 4 | 4.82 | 2.16 | 33.265 | 7.83 | 16.01 | 3.65 | 3.86 |
| 5 | 10.72 | 3.35 | 15.535 | 9.71 | 4.94 | 6.03 | 10.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51633 / 64.14 |  |
| 2 | infinity | d2 | air |  |
| 3 | 16.483 | 1 | 1.90366 / 31.32 | element 1 |
| 4 | 9.136 | 2.99 | air |  |
| 5 | 25.002 | 1.2 | 1.74156 / 49.21 | element 2, asphere |
| 6 | 7.954 | 5.71 | air | asphere |
| 7 | -10.201 | 0.8 | 1.58313 / 59.38 | element 3 |
| 8 | -22.001 | 0.1 | air |  |
| 9 | 58.579 | 1.65 | 1.94595 / 17.98 | element 4 |
| 10 | -58.579 | d10 | air |  |
| 11 | infinity | 0.4 | air | stop |
| 12 | 9.459 | 3.81 | 1.74156 / 49.21 | element 5, asphere |
| 13 | -45.759 | 0.59 | air | asphere |
| 14 | 10.603 | 2.45 | 1.59282 / 68.63 | element 6 |
| 15 | -36.803 | 0.01 | 1.56384 / 60.67 | element 7 |
| 16 | -36.803 | 0.5 | 1.85478 / 24.8 | element 8 |
| 17 | 6.29 | 1.3 | air |  |
| 18 | 56.152 | 1.37 | 1.801 / 34.97 | element 9 |
| 19 | -18.872 | d19 | air |  |
| 20 | -34.286 | 0.7 | 1.84666 / 23.78 | element 10 |
| 21 | 66.271 | d21 | air |  |
| 22 | 15.842 | 1.71 | 1.80477 / 40.89 | element 11, asphere |
| 23 | -23.97 | 1 | air | asphere |
| 24 | infinity | 1.32 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.51 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 9.42E-05 | -5.4999E-07 | 1.7387E-08 | 4.1853E-11 |
| 6 | 0 | -1.17E-04 | -4.1502E-07 | -5.201E-08 | 1.2772E-09 |
| 12 | 0 | -1.0896E-04 | -5.2666E-07 | -1.6E-08 | 0 |
| 13 | 0 | 1.0717E-04 | -1.1407E-06 | 0 | 0 |
| 22 | 0 | -9.1738E-06 | -2.074E-05 | 2.7346E-07 | 0 |
| 23 | 0 | 4.2532E-04 | -4.2106E-05 | 1.3945E-06 | -2.0731E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.26 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.42 deg, position 1 | 3.084 | mm | 0.0617 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.17 | mm | 0.0287 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 15.96 | mm | 0.0638 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 4.82 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 10.72 | mm | 0.0429 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
