# Zoom lens, 10 elements, 4.73 to 22.74 mm, f/1.85 to 2.85

- lens: US8804249B2/example-3
- source: US8804249B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.73 to 22.74
- f_number: 1.85 to 2.85
- half_field_deg: 39.43 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 6 aspheric surfaces. The focal length is 4.73 to 22.74 mm at f/1.85 to
2.85, with a half field of 39.43 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.73 | 1.85 | 39.43 | 0.3 | 17.88 | 3.4 | 4.65 |
| 2 | 10 | 2.25 | 21.18 | 5.3 | 7.24 | 4.9 | 7.1 |
| 3 | 22.74 | 2.85 | 9.405 | 13.06 | 1.8 | 9.65 | 8.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.66 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 19.604 | 2.76 | 1.804 / 46.57 | element 2 |
| 3 | 250 | d3 | air |  |
| 4 | 58.125 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 6.699 | 3.84 | air |  |
| 6 | -21.122 | 0.4 | 1.8061 / 40.88 | element 4, asphere |
| 7 | 23.022 | 0.34 | air | asphere |
| 8 | 17.315 | 1.69 | 1.94595 / 17.98 | element 5 |
| 9 | -98.092 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.731 | 1.68 | 1.7432 / 49.34 | element 6, asphere |
| 12 | 246.865 | 0.79 | air | asphere |
| 13 | 8.537 | 2 | 1.7432 / 49.34 | element 7 |
| 14 | 63.403 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 5.608 | 1.18 | air |  |
| 16 | 49.163 | 0.96 | 1.497 / 81.54 | element 9 |
| 17 | -20.321 | d17 | air | asphere |
| 18 | 11.313 | 1.35 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 45.455 | d19 | air |  |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -5.93545E-05 | 2.86778E-07 | -2.74981E-08 |
| 7 | 0 | -6E-05 | 0 | 0 |
| 11 | 0 | -1.8668E-05 | -5.50076E-06 | 2.53509E-07 |
| 12 | 0 | 1.79442E-04 | -5.24506E-06 | 2.66353E-07 |
| 17 | 0 | 3.58709E-05 | 1.71231E-06 | 3.87569E-07 |
| 18 | 0 | -1.28657E-04 | 5.07538E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.73 | mm | 0.0189 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 22.74 | mm | 0.091 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
