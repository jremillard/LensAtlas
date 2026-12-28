# Zoom lens, 11 elements, 4.33 to 70.64 mm, f/2.87 to 5.74

- lens: US8416505B2/example-2
- source: US8416505B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 70.64
- f_number: 2.87 to 5.74
- half_field_deg: 43.89 to 3.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.33 to 70.64 mm at f/2.87 to
5.74, with a half field of 43.89 to 3.08 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 2.87 | 43.89 | 0.46 | 15.8 | 3.37 | 0.72 | 1.7 | 0.5 |
| 2 | 13.24 | 4.44 | 15.675 | 8.08 | 7.6 | 3.75 | 6.24 | 2.2 | 0.54 |
| 3 | 70.64 | 5.74 | 3.085 | 21.66 | 0.54 | 3.92 | 10.69 | 1.5 | 0.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.097 | 0.83 | 1.801 / 34.97 | element 1 |
| 2 | 17.249 | 3 | 1.497 / 81.54 | element 2 |
| 3 | 111.151 | 0.15 | air |  |
| 4 | 19.58 | 2.23 | 1.497 / 81.54 | element 3 |
| 5 | 100.64 | d5 | air |  |
| 6 | -347.813 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 5.878 | 2.34 | air |  |
| 8 | -24.308 | 0.4 | 1.72916 / 54.68 | element 5 |
| 9 | 17.062 | 0.2 | air |  |
| 10 | 10.971 | 1.13 | 1.94595 / 17.98 | element 6 |
| 11 | 40.238 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 6.146 | 2.96 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -18.801 | 0.74 | air | asphere |
| 15 | 20.683 | 0.4 | 1.90366 / 31.31 | element 8 |
| 16 | 4.568 | 2.72 | 1.51633 / 64.14 | element 9 |
| 17 | -7.182 | d17 | air |  |
| 18 | -5.206 | 0.4 | 1.51633 / 64.14 | element 10 |
| 19 | 9.484 | d19 | air |  |
| 20 | 144.745 | 2.16 | 1.53071 / 55.6 | element 11 |
| 21 | -6.167 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -8.87758E-04 | -1.88845E-05 | -2.83426E-06 |
| 14 | 0 | 1.44309E-04 | -2.85426E-05 | -2.32488E-06 |
| 21 | 0 | 1.22391E-03 | -1.76446E-05 | 6.07832E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.0173 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.24 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 70.64 | mm | 0.283 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
