# Zoom lens, 11 elements, 14.28 to 41.18 mm, f/3.5 to 5.3

- lens: US9823452B2/example-5
- source: US9823452B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.28 to 41.18
- f_number: 3.5 to 5.3
- half_field_deg: 40.72 to 15.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 14.28 to 41.18 mm at f/3.5 to
5.3, with a half field of 40.72 to 15.26 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 14.28 | 3.5 | 40.715 | 6.51 | 12.17 | 10.11 | 1 |
| 2 | 24.29 | 4 | 25.155 | 6.21 | 5.11 | 6.12 | 14 |
| 3 | 41.18 | 5.3 | 15.26 | 4.88 | 1 | 4.65 | 32.05 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.216 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 11.07 | 4.9 | air |  |
| 3 | 203.022 | 1.6 | 1.55332 / 71.68 | element 2, asphere |
| 4 | 93.893 | 1.16 | air | asphere |
| 5 | 25.426 | 2.3 | 1.84666 / 23.78 | element 3 |
| 6 | 146.645 | d6 | air |  |
| 7 | -16.572 | 1.2 | 1.80139 / 45.45 | element 4 |
| 8 | -45.357 | d8 | air |  |
| 9 | 24.846 | 2.31 | 1.72903 / 54.04 | element 5, asphere |
| 10 | -39.549 | 1 | air | asphere |
| 11 | infinity | 5 | air | stop |
| 12 | 33.616 | 4 | 1.497 / 81.54 | element 6 |
| 13 | -14.355 | 1.65 | 1.90366 / 31.32 | element 7 |
| 14 | -41.305 | 2.96 | air |  |
| 15 | 129.146 | 1.8 | 1.91082 / 35.25 | element 8 |
| 16 | 12.853 | 4.67 | 1.55332 / 71.68 | element 9 |
| 17 | -28.704 | d17 | air |  |
| 18 | 137.351 | 3.4 | 1.84666 / 23.78 | element 10 |
| 19 | -31.007 | 4.19 | air |  |
| 20 | -13.75 | 1.5 | 1.62263 / 58.16 | element 11, asphere |
| 21 | -2327.054 | d21 | air | asphere |
| 22 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.07303E-04 | -3.20667E-07 | 2.39609E-09 | 0 |
| 4 | 0 | 1.39527E-04 | -6.16173E-07 | 2.49705E-09 | -3.45905E-11 |
| 9 | 0 | 1.5598E-06 | 1.78197E-07 | -3.06591E-09 | 0 |
| 10 | 0.225 | 1.93346E-05 | 1.9151E-07 | -3.33733E-09 | 0 |
| 20 | 0 | 9.92179E-05 | 1.35047E-07 | 2.28183E-09 | 0 |
| 21 | 0 | 4.4548E-05 | -1.69796E-07 | 1.99574E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28 | mm | 0.0571 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.715 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.29 | mm | 0.0972 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 41.18 | mm | 0.165 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
