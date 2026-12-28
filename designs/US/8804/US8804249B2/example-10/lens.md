# Zoom lens, 11 elements, 4.7 to 22.46 mm, f/1.95 to 2.89

- lens: US8804249B2/example-10
- source: US8804249B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 22.46
- f_number: 1.95 to 2.89
- half_field_deg: 39.05 to 9.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 7 aspheric surfaces. The focal length is 4.7 to 22.46 mm at f/1.95 to
2.89, with a half field of 39.05 to 9.44 degrees. The table gives 3 positions.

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
| 1 | 4.7 | 1.95 | 39.045 | 0.3 | 18.43 | 5.38 | 3.45 |
| 2 | 10.29 | 2.32 | 20.48 | 5.6 | 6.66 | 6.75 | 6.22 |
| 3 | 22.46 | 2.89 | 9.44 | 12.94 | 1.8 | 12.25 | 6.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.312 | 0.6 | 1.94595 / 17.98 | element 1 |
| 2 | 19 | 2.87 | 1.804 / 46.57 | element 2 |
| 3 | 170.948 | d3 | air |  |
| 4 | 60 | 0.4 | 1.91082 / 35.25 | element 3 |
| 5 | 6.5 | 3.85 | air |  |
| 6 | -17.476 | 0.4 | 1.8061 / 40.92 | element 4, asphere |
| 7 | 35.984 | 0.3 | air | asphere |
| 8 | 23.144 | 1.8 | 1.94595 / 17.98 | element 5 |
| 9 | -47 | d9 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 8.395 | 2 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -104.289 | 1.28 | air | asphere |
| 13 | 12.96 | 1.3 | 1.7432 / 49.34 | element 7 |
| 14 | -185.847 | 0.4 | 1.8081 / 22.76 | element 8 |
| 15 | 6.953 | 1 | air |  |
| 16 | 155.749 | 1.01 | 1.497 / 81.54 | element 9 |
| 17 | -16.453 | d17 | air | asphere |
| 18 | 9.203 | 1.25 | 1.52542 / 55.78 | element 10, asphere |
| 19 | 30 | d19 | air |  |
| 20 | -29 | 0.5 | 1.52542 / 55.78 | element 11, asphere |
| 21 | -63.709 | 0.4 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.41465E-05 | -7.15645E-06 | 1.70017E-07 | -3.54562E-09 |
| 7 | 0 | -3.13273E-05 | -5.80335E-06 | 9.38249E-08 | -1.34702E-09 |
| 11 | 0 | -5.32267E-05 | 1.38711E-06 | -1.22321E-07 | -8.75101E-10 |
| 12 | 0 | 2.51071E-04 | -3.49406E-08 | -1.79863E-07 | 0 |
| 17 | 0 | 4.13729E-05 | 4.26591E-06 | 9.35627E-07 | 0 |
| 18 | 0 | -7.25152E-05 | -1.54743E-06 | 1.31128E-07 | -1.9431E-09 |
| 20 | 0 | -1.04341E-03 | 6.83789E-05 | -2.33834E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 10.29 | mm | 0.0412 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 22.46 | mm | 0.0898 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
