# Zoom lens, 19 elements, 18.49 to 131.47 mm, f/3.6 to 5.88

- lens: US10222594B2/embodiment-3
- source: US10222594B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.49 to 131.47
- f_number: 3.6 to 5.88
- half_field_deg: 36.46 to 5.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 19 elements and one aspheric surface. The focal length is 18.49 to
131.47 mm at f/3.6 to 5.88, with a half field of 36.46 to 5.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d28 | d31 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.49 | 3.6 | 36.46 | 0.85 | 19.79 | 1.82 | 3.58 | 1.99 | 9.07 | 3 | 6.98 |
| 2 | 47.96 | 5.29 | 15.9 | 13.91 | 7.38 | 3.08 | 2.31 | 3.19 | 7.87 | 2.39 | 23.88 |
| 3 | 131.47 | 5.88 | 5.93 | 35.72 | 1.77 | 4.22 | 1.18 | 1.08 | 9.98 | 8.97 | 25.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.879 | 0.8 | 1.90366 / 31.3 | element 1 |
| 2 | 41.106 | 5.94 | 1.497 / 81.5 | element 2 |
| 3 | 543.623 | 0.15 | air |  |
| 4 | 42.8 | 4.62 | 1.60311 / 60.6 | element 3 |
| 5 | 388.84 | d5 | air |  |
| 6 | 96.726 | 0.8 | 1.8515 / 40.8 | element 4 |
| 7 | 13.102 | 5.37 | air |  |
| 8 | -42.584 | 0.7 | 1.816 / 46.6 | element 5 |
| 9 | 38.38 | 0.18 | air |  |
| 10 | 28.079 | 4.83 | 1.85478 / 24.8 | element 6 |
| 11 | -23.418 | 0.5 | air |  |
| 12 | -20.197 | 0.65 | 1.83481 / 42.7 | element 7 |
| 13 | 1034.192 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 18.341 | 1.72 | 1.56384 / 60.7 | element 8 |
| 16 | 134.844 | 0.56 | air |  |
| 17 | 14.201 | 0.9 | 2.001 / 29.1 | element 9 |
| 18 | 10.095 | 3.97 | 1.497 / 81.5 | element 10 |
| 19 | -317.472 | d19 | air |  |
| 20 | -29.361 | 2.47 | 1.90366 / 31.3 | element 11 |
| 21 | -12.951 | 0.5 | 1.6968 / 55.5 | element 12 |
| 22 | 38.987 | d22 | air |  |
| 23 | 23.574 | 4.51 | 1.58913 / 61.1 | element 13 |
| 24 | -23.063 | 0.8 | 1.84666 / 23.8 | element 14 |
| 25 | 381.35 | 0.15 | air |  |
| 26 | 16.862 | 3.31 | 1.58313 / 59.4 | element 15 |
| 27 | -122.885 | 0.17 | air | asphere |
| 28 | infinity | d28 | air |  |
| 29 | 94.84 | 1.28 | 1.76182 / 26.5 | element 16 |
| 30 | -67.463 | 0.85 | 1.6968 / 55.5 | element 17 |
| 31 | 17.348 | d31 | air |  |
| 32 | -30.407 | 0.65 | 1.713 / 53.9 | element 18 |
| 33 | -86.219 | d33 | air |  |
| 34 | 34.265 | 3.5 | 1.48749 / 70.2 | element 19 |
| 35 | 260.833 | d35 | air |  |
| 36 | infinity | 1 | 1.544 / 60 |  |
| 37 | infinity | 1.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | 0 | 1.22222E-04 | -1.4717E-07 | 3.40622E-09 | -3.8975E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.49 | mm | 0.074 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.51 | mm | 0.038 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 47.96 | mm | 0.192 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.41 | mm | 0.106 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 131.47 | mm | 0.526 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.01 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
