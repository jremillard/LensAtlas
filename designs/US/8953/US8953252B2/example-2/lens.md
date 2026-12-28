# Zoom lens, 10 elements, 4.55 to 35.65 mm, f/2.65 to 5.46

- lens: US8953252B2/example-2
- source: US8953252B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.55 to 35.65
- f_number: 2.65 to 5.46
- half_field_deg: 39.54 to 6.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 8 aspheric surfaces. The focal length is 4.55 to 35.65 mm at f/2.65 to
5.46, with a half field of 39.54 to 6.16 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 2.65 | 39.54 | 0.45 | 18.68 | 2.24 | 2.81 | 2.74 |
| 2 | 16.94 | 4.2 | 12.235 | 8.92 | 5.94 | 4.02 | 8.69 | 2 |
| 3 | 69.79 | 6.5 | 3.23 | 19.1 | 0.54 | 4.06 | 18.03 | 0.63 |
| 4 | 8.43 | 3.25 | 23.67 | 3.06 | 9.9 | 3.46 | 4.7 | 2.47 |
| 5 | 35.65 | 5.46 | 6.155 | 14.65 | 3.1 | 4.21 | 13.99 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.41 | 0.8 | 1.63493 / 23.9 | element 1, asphere |
| 2 | 14.459 | 0.1 | air |  |
| 3 | 13.681 | 3.64 | 1.53071 / 55.69 | element 2 |
| 4 | -65.212 | d4 | air | asphere |
| 5 | -84.556 | 0.4 | 1.83481 / 42.71 | element 3 |
| 6 | 6.379 | 3.36 | air |  |
| 7 | -7.908 | 0.45 | 1.53071 / 55.69 | element 4, asphere |
| 8 | 20.528 | 0.17 | air |  |
| 9 | 13.407 | 2.07 | 1.63493 / 23.9 | element 5 |
| 10 | -22.785 | d10 | air | asphere |
| 11 | infinity | 0.66 | air | stop |
| 12 | 6.354 | 2.08 | 1.58313 / 59.38 | element 6, asphere |
| 13 | -24.704 | 0.98 | air | asphere |
| 14 | 12.638 | 0.74 | 1.90366 / 31.32 | element 7 |
| 15 | 4.379 | 2.68 | 1.48749 / 70.23 | element 8 |
| 16 | -16.23 | d16 | air |  |
| 17 | 43.686 | 0.4 | 1.53071 / 55.69 | element 9 |
| 18 | 4.437 | d18 | air |  |
| 19 | 149.868 | 2.43 | 1.53071 / 55.69 | element 10, asphere |
| 20 | -8.366 | d20 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.4 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.14602E-06 | 1.48986E-08 | 5.90757E-10 | 0 |
| 4 | 0 | 2.55043E-05 | 4.17894E-08 | 5.25814E-10 | 0 |
| 7 | 0 | 5.06184E-04 | 4.68587E-07 | 8.51029E-08 | 0 |
| 10 | 0 | 2.25234E-04 | -8.01083E-07 | 0 | 0 |
| 12 | 0 | -4.07973E-04 | 7.55715E-06 | -1.35275E-06 | 5.42422E-08 |
| 13 | 0 | 3.31373E-04 | 1.07658E-05 | -1.59782E-06 | 7.28276E-08 |
| 19 | 0 | 1.30784E-04 | 2.57915E-05 | 0 | 0 |
| 20 | 0 | 7.54269E-04 | -4.16843E-06 | 7.7665E-07 | -6.49906E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 16.94 | mm | 0.0678 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 69.79 | mm | 0.279 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 8.43 | mm | 0.0337 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 35.65 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
