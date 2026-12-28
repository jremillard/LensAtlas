# Zoom lens, 7 elements, 4.14 to 15.89 mm, f/2.94 to 6.43

- lens: US8879162B2/example-16
- source: US8879162B2
- example: Example 16, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.14 to 15.89
- f_number: 2.94 to 6.43
- half_field_deg: 47.31 to 12.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.14 to 15.89 mm at
f/2.94 to 6.43, with a half field of 47.31 to 12.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.14 | 2.94 | 47.315 | 11.82 | 2.88 | 2.18 |
| 2 | 7.9 | 4.08 | 25.555 | 5.24 | 7.45 | 2.05 |
| 3 | 15.89 | 6.43 | 12.99 | 1.37 | 16.7 | 2.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50.455 | 0.3 | 1.6779 / 55.34 | element 1, asphere |
| 2 | 4.974 | 1.75 | air | asphere |
| 3 | 6.979 | 1.45 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 11.559 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.507 | 1.64 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -11.278 | 0.1 | air | asphere |
| 8 | 6.745 | 1.34 | 1.58313 / 59.38 | element 4 |
| 9 | -10.617 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.059 | d10 | air |  |
| 11 | -30 | 1.7 | 1.5311 / 55.91 | element 6 |
| 12 | -6.486 | d12 | air | asphere |
| 13 | -20 | 0.6 | 1.5311 / 55.91 | element 7, asphere |
| 14 | -20 | 0.35 | air |  |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.41848E-03 | -3.61224E-05 | 2.59203E-07 | 0 |
| 2 | -0.681 | 1.11701E-03 | 7.15746E-05 | -6.98755E-07 | 0 |
| 3 | 0 | -1.91054E-03 | 0 | 0 | 0 |
| 4 | 0 | -1.8217E-03 | -1.55989E-05 | 5.32667E-07 | -4.35573E-08 |
| 6 | -0.611 | -4.86853E-04 | -1.84631E-05 | 6.8615E-06 | 0 |
| 7 | 0 | 9.29477E-04 | -3.869E-05 | 8.80117E-06 | 0 |
| 12 | 0 | 1.03184E-03 | -1.29944E-05 | 8.27632E-08 | 1.355E-08 |
| 13 | 0 | 3.00631E-04 | -7.68117E-05 | 2.34649E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 7.9 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 15.89 | mm | 0.0636 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
