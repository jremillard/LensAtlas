# Zoom lens, 8 elements, 5.06 to 24.29 mm, f/2.01 to 3.13

- lens: US8804249B2/example-14
- source: US8804249B2
- example: Example 14, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 2.01 to 3.13
- half_field_deg: 38.13 to 9.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.06 to 24.29 mm at f/2.01 to
3.13, with a half field of 38.13 to 9.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 2.01 | 38.135 | 0.3 | 18.53 | 6.16 | 2.8 |
| 2 | 11.08 | 2.48 | 19.815 | 5.96 | 6.55 | 6.99 | 6.12 |
| 3 | 24.29 | 3.13 | 9.135 | 14.87 | 1.45 | 12.25 | 7.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.051 | 2.02 | 1.497 / 81.54 | element 1 |
| 2 | 187.279 | d2 | air |  |
| 3 | 60.222 | 0.7 | 1.883 / 40.76 | element 2 |
| 4 | 6.923 | 3.26 | air |  |
| 5 | -21.75 | 0.6 | 1.883 / 40.76 | element 3 |
| 6 | 96.915 | 0.2 | air |  |
| 7 | 17.396 | 1.39 | 1.92286 / 18.9 | element 4 |
| 8 | 211.623 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.347 | 1.99 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -26.375 | 0.1 | air | asphere |
| 12 | 7.95 | 2.12 | 1.91082 / 35.25 | element 6 |
| 13 | 1794.936 | 0.45 | 1.8081 / 22.76 | element 7 |
| 14 | 4.35 | d14 | air |  |
| 15 | 9.728 | 1.8 | 1.52542 / 55.78 | element 8, asphere |
| 16 | 70 | d16 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.40623E-04 | -1.06642E-06 | -4.5367E-08 |
| 11 | 0 | 9.85056E-05 | 1.32195E-06 | 0 |
| 15 | 0 | -1.04711E-04 | 1.04972E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 11.08 | mm | 0.0443 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
