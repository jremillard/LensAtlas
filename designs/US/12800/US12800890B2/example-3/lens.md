# Zoom lens, 10 elements, 14.4 to 29.1 mm, f/4.1 to 6.4

- lens: US12800890B2/example-3
- source: US12800890B2
- example: Numerical Example 3, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 29.1
- f_number: 4.1 to 6.4
- half_field_deg: 43.4 to 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus, and image
pickup system". It has 10 elements and 4 aspheric surfaces. The focal length is 14.4 to 29.1 mm at
f/4.1 to 6.4, with a half field of 43.4 to 24.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 4.1 | 43.4 | 15.91 | 1.52 | 1.79 |
| 2 | 20.11 | 5.05 | 32 | 8.35 | 1 | 9.88 |
| 3 | 29.1 | 6.4 | 24.9 | 0.78 | 5.75 | 12.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.561 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 11.453 | 4.23 | air |  |
| 3 | 32.011 | 2.5 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 17.762 | 2.6 | air | asphere |
| 5 | 35.611 | 3.92 | 1.84666 / 23.8 | element 3 |
| 6 | 295.075 | d6 | air |  |
| 7 | 21.604 | 5.36 | 1.7725 / 49.6 | element 4 |
| 8 | -124.853 | 2.01 | air |  |
| 9 | infinity | 1.38 | air | stop |
| 10 | 12.132 | 1.83 | 1.60311 / 60.6 | element 5 |
| 11 | 44.069 | 0.37 | air |  |
| 12 | -41.117 | 1 | 1.69895 / 30.1 | element 6 |
| 13 | 11.231 | 0.53 | air |  |
| 14 | 23.494 | 3.51 | 1.59282 / 68.6 | element 7 |
| 15 | -19.891 | d15 | air |  |
| 16 | -28.509 | 2 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -97.03 | d17 | air | asphere |
| 18 | -2406.291 | 1 | 1.618 / 63.4 | element 9 |
| 19 | 51.44 | 5.98 | air |  |
| 20 | 56.259 | 6.1 | 1.63854 / 55.4 | element 10 |
| 21 | -42.231 | 13.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.30355E-04 | 8.21595E-07 | -4.36076E-09 |
| 4 | 0 | -2.09893E-04 | 7.93554E-07 | -6.47934E-09 |
| 16 | 0 | 2.01749E-04 | 1.42226E-06 | -3.81941E-08 |
| 17 | 0 | 2.13559E-04 | 9.56327E-07 | -2.86682E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.95 | mm | 0.0558 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 20.11 | mm | 0.0804 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.95 | mm | 0.0558 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.95 | mm | 0.0558 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
