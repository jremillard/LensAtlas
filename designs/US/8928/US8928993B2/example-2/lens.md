# Zoom lens, 9 elements, 5.05 to 19.49 mm, f/1.85 to 2.73

- lens: US8928993B2/example-2
- source: US8928993B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 19.49
- f_number: 1.85 to 2.73
- half_field_deg: 38.02 to 11.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.05 to 19.49 mm at f/1.85 to
2.73, with a half field of 38.02 to 11.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 1.85 | 38.015 | 0.35 | 18.8 | 1.99 | 4.46 |
| 2 | 9.42 | 2.2 | 22.88 | 4.7 | 7.73 | 3.52 | 6.13 |
| 3 | 19.49 | 2.73 | 11.215 | 13.13 | 1.1 | 7.19 | 7.88 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.677 | 1.86 | 1.59282 / 68.63 | element 1 |
| 2 | -273.418 | d2 | air |  |
| 3 | 110.799 | 0.4 | 1.91082 / 35.25 | element 2 |
| 4 | 7.794 | 3.32 | air |  |
| 5 | -19.599 | 0.4 | 1.56732 / 42.82 | element 3 |
| 6 | 47.981 | 0.3 | air |  |
| 7 | 18.215 | 1.42 | 1.94595 / 17.98 | element 4 |
| 8 | 255.19 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.622 | 1.76 | 1.7432 / 49.29 | element 5, asphere |
| 11 | -502.038 | 0.1 | air | asphere |
| 12 | 9.543 | 2.41 | 1.83481 / 42.71 | element 6 |
| 13 | -55.013 | 0.4 | 1.84666 / 23.78 | element 7 |
| 14 | 4.926 | 1.6 | air |  |
| 15 | -24.221 | 1.25 | 1.6935 / 53.21 | element 8 |
| 16 | -12.469 | d16 | air | asphere |
| 17 | 9.243 | 1.58 | 1.52542 / 55.78 | element 9, asphere |
| 18 | 28 | d18 | air |  |
| 19 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.62944E-04 | -2.85442E-06 | -9.83142E-08 |
| 11 | 0 | 1.52229E-04 | -4.19409E-06 | 0 |
| 16 | 0 | -1.8393E-05 | 3.8717E-06 | 0 |
| 17 | 0 | -9.8074E-05 | 7.73598E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.42 | mm | 0.0377 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 19.49 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
