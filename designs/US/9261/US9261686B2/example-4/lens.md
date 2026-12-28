# Zoom lens, 9 elements, 28.82 to 67.9 mm, f/3.59 to 5.74

- lens: US9261686B2/example-4
- source: US9261686B2
- example: Example 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 67.9
- f_number: 3.59 to 5.74
- half_field_deg: 36.9 to 17.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 9 elements
and 5 aspheric surfaces. The focal length is 28.82 to 67.9 mm at f/3.59 to 5.74, with a half field
of 36.9 to 17.67 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.82 | 3.59 | 36.9 | 28.668 | 2.99 | 4.959 |
| 2 | 44.26 | 4.5 | 26.05 | 11.704 | 8.085 | 8.477 |
| 3 | 67.9 | 5.74 | 17.67 | 1.2 | 14.42 | 16.115 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.0816 | 1.5 | 1.8348 / 42.72 | element 1 |
| 2 | 18.3083 | 8.527 | air |  |
| 3 | -130.0576 | 1 | 1.744 / 44.72 | element 2 |
| 4 | 47.1173 | 1.619 | air |  |
| 5 | 31.3904 | 2.503 | 1.9229 / 20.88 | element 3 |
| 6 | 57.9296 | d6 | air |  |
| 7 | 21.275 | 3.573 | 1.5831 / 59.46 | element 4, asphere |
| 8 | -91.5125 | 3.432 | air | asphere |
| 9 | infinity | 1.2 | air | stop |
| 10 | 22.7124 | 3.075 | 1.497 / 81.61 | element 5 |
| 11 | -50.8068 | 0.9 | 1.6398 / 34.57 | element 6 |
| 12 | 16.8378 | 3.965 | air |  |
| 13 | 29.9134 | 2.5 | 1.5831 / 59.46 | element 7, asphere |
| 14 | -58.0071 | d14 | air | asphere |
| 15 | -275.9198 | 0.8 | 1.6935 / 53.2 | element 8 |
| 16 | 27.696 | d16 | air | asphere |
| 17 | -41.2519 | 3.12 | 1.7495 / 35.04 | element 9 |
| 18 | -27.9283 | 30.521 | air |  |
| 19 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.98377E-06 | -5.79927E-08 | 4.30524E-10 |
| 8 | 0 | 1.00321E-05 | -4.12693E-08 | 3.39391E-10 |
| 13 | 0 | 2.63642E-05 | -3.31405E-07 | 1.10828E-08 |
| 14 | 0 | 3.68743E-05 | -3.76569E-07 | 1.27129E-08 |
| 16 | 0 | 2.00869E-05 | -1.53748E-07 | 6.54544E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 44.26 | mm | 0.177 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
