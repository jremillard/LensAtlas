# Zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.46 to 6

- lens: US7859765B2/example-12
- source: US7859765B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.46 to 6
- half_field_deg: 33.49 to 11.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.46 to 6, with a half field of 33.49 to 11.03 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.46 | 33.49 | 0.4 | 14.62 | 3.7 | 9.01 |
| 2 | 10.9 | 4.47 | 18.89 | 3.54 | 6.77 | 5.34 | 12.08 |
| 3 | 18.61 | 6 | 11.025 | 1.81 | 1.8 | 12.85 | 11.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 9.032 | 1.22 | air |  |
| 3 | infinity | 6.1 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 41.629 | 1.5 | 1.80139 / 45.45 | element 2, asphere |
| 6 | -19.789 | d6 | air | asphere |
| 7 | -14.224 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 11.048 | 1.54 | 1.82114 / 24.06 | element 4 |
| 9 | -98.307 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.593 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 12 | 6.682 | 0.6 | 1.84666 / 23.78 | element 6 |
| 13 | 4.377 | 2.5 | 1.59201 / 67.02 | element 7 |
| 14 | -301.863 | d14 | air | asphere |
| 15 | -36.896 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -3936.644 | d16 | air |  |
| 17 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.27 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.51545E-04 | -1.39542E-05 | -1.03098E-06 | 0 |
| 6 | 20.18 | -3.60247E-05 | 8.08672E-06 | -2.36692E-06 | 1.12404E-07 |
| 9 | 0 | 4.00371E-06 | 4.88468E-07 | -7.59255E-08 | 5.60939E-09 |
| 11 | 0 | -6.71385E-05 | 5.65756E-06 | -5.44207E-08 | 0 |
| 14 | 0 | 1.24426E-03 | 2.67466E-05 | 5E-06 | 0 |
| 15 | 0 | -1.29666E-04 | 3.85564E-05 | -4.52432E-06 | 1.98277E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.16 | mm | 0.0406 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.49 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.24 | mm | 0.053 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 12.43 | mm | 0.0497 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
