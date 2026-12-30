# Zoom lens, 13 elements, 28.84 to 72.75 mm, f/4.13 to 4.12

- lens: US9086562B2/example-8
- source: US9086562B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.75
- f_number: 4.13 to 4.12
- half_field_deg: 37.34 to 15.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 13
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.75 mm at f/4.13 to 4.12, with a
half field of 37.34 to 15.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d12 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.13 | 37.34 | 1 | 21.082 | 3.599 | 7.707 | 25 |
| 2 | 45.5 | 4.12 | 24.7 | 18.024 | 8.663 | 4.516 | 6.79 | 32.501 |
| 3 | 72.75 | 4.12 | 15.93 | 32.597 | 1.5 | 2 | 9.306 | 47.291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.739 | 2.011 | 1.85505 / 23.78 | element 1 |
| 2 | 33.883 | 9.288 | 1.59489 / 68.62 | element 2 |
| 3 | 81.86 | d3 | air |  |
| 4 | 79.394 | 0.08 | 1.5529 / 45 | element 3, asphere |
| 5 | 62.48 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 13.493 | 6.594 | air |  |
| 7 | 40.836 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 32.167 | 0.5 | air |  |
| 9 | 34.262 | 3.164 | 1.85505 / 23.78 | element 6 |
| 10 | 4834.575 | 2.086 | air |  |
| 11 | -32.954 | 1.157 | 1.81081 / 40.73 | element 7, asphere |
| 12 | -71.45 | d12 | air |  |
| 13 | 306.838 | 2.5 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -35.558 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 22.319 | 4 | 1.59489 / 68.62 | element 9 |
| 17 | 44.04 | 6.166 | air |  |
| 18 | -55.638 | 1.669 | 1.91048 / 31.31 | element 10 |
| 19 | 24.555 | 5 | 1.56605 / 60.83 | element 11 |
| 20 | 89.468 | 0.915 | air |  |
| 21 | 31.013 | 6 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -23.519 | d22 | air | asphere |
| 23 | 283.954 | 2.593 | 1.59412 / 67.02 | element 13 |
| 24 | 29.107 | d24 | air | asphere |
| 25 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.5754E-05 | -3.9397E-08 | 5.2796E-11 | -1.1079E-13 |
| 11 | 0 | 1.2586E-05 | 9.0043E-08 | -5.0154E-10 | 3.7829E-12 |
| 13 | 0 | -1.6036E-05 | -1.1676E-07 | 1.2413E-09 | -9.5594E-12 |
| 14 | 0 | -1.321E-05 | -8.7171E-08 | 8.5369E-10 | -7.5312E-12 |
| 21 | 0 | -2.2995E-05 | 6.6061E-08 | -4.4477E-10 | 8.0162E-13 |
| 22 | 0 | 1.3371E-05 | 1.8439E-08 | -1.164E-10 | -3.4562E-13 |
| 24 | 0 | -1.1939E-06 | -6.8881E-09 | 2.716E-10 | -1.1097E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 72.75 | mm | 0.291 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 10 of the 11 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For
  example, 1.51872 is the glass or plastic with 1.51680 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
